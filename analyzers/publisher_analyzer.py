from __future__ import annotations

import pandas as pd

from analyzer import AnalysisResult, Analyzer


class PublisherAnalyzer(Analyzer):
    @property
    def name(self) -> str:
        return "Publisher Analysis"

    @property
    def chart_key(self) -> str:
        return "publisher_analysis"

    def analyze(self, data: pd.DataFrame) -> AnalysisResult:
        empty_result = pd.DataFrame(columns=["publisher", "book_count"])
        if data.empty:
            return AnalysisResult(
                title=self.name,
                data=empty_result,
                summary="Dataset is empty. No publisher analysis can be produced.",
            )

        publishers = data["publisher"].fillna("Unknown")
        publisher_counts = (
            publishers.value_counts(dropna=False)
            .rename_axis("publisher")
            .reset_index(name="book_count")
        )

        if publisher_counts.empty:
            summary = "No publisher values were available to analyze."
        else:
            top_publisher = publisher_counts.iloc[0]
            summary = (
                f"Found {len(publisher_counts)} publishers. "
                f"Top publisher: {top_publisher['publisher']} "
                f"({int(top_publisher['book_count'])} books)."
            )

        return AnalysisResult(title=self.name, data=publisher_counts, summary=summary)
