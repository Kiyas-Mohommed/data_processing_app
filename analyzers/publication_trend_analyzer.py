from __future__ import annotations

import pandas as pd

from analyzer import AnalysisResult, Analyzer


class PublicationTrendAnalyzer(Analyzer):
    @property
    def name(self) -> str:
        return "Publication Trends"

    @property
    def chart_key(self) -> str:
        return "publication_trends"

    def analyze(self, data: pd.DataFrame) -> AnalysisResult:
        empty_result = pd.DataFrame(columns=["publication_year", "book_count"])
        if data.empty:
            return AnalysisResult(
                title=self.name,
                data=empty_result,
                summary="Dataset is empty. No publication trend can be calculated.",
            )

        yearly_data = data.dropna(subset=["publication_year"])
        if yearly_data.empty:
            return AnalysisResult(
                title=self.name,
                data=empty_result,
                summary="No valid publication years were found in the dataset.",
            )

        trend = (
            yearly_data.groupby("publication_year")
            .size()
            .reset_index(name="book_count")
            .sort_values("publication_year")
        )
        trend["publication_year"] = trend["publication_year"].astype(int)

        peak_row = trend.loc[trend["book_count"].idxmax()]
        summary = (
            f"Analyzed {int(trend['book_count'].sum())} books across {len(trend)} years. "
            f"Peak year: {int(peak_row['publication_year'])} "
            f"({int(peak_row['book_count'])} books)."
        )

        return AnalysisResult(title=self.name, data=trend, summary=summary)
