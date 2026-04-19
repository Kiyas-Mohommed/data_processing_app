from __future__ import annotations

import pandas as pd

from analyzer import AnalysisResult, Analyzer


class YearLanguageAnalyzer(Analyzer):
    @property
    def name(self) -> str:
        return "Year-wise Language Analysis"

    @property
    def chart_key(self) -> str:
        return "year_language"

    def analyze(self, data: pd.DataFrame) -> AnalysisResult:
        if data.empty:
            return AnalysisResult(
                title=self.name,
                data=pd.DataFrame(columns=["publication_year"]),
                summary="Dataset is empty. No year-language analysis can be calculated.",
            )

        prepared = data.dropna(subset=["publication_year"]).copy()
        if prepared.empty:
            return AnalysisResult(
                title=self.name,
                data=pd.DataFrame(columns=["publication_year"]),
                summary="No valid publication years were found in the dataset.",
            )

        prepared["language"] = prepared["language"].fillna("Unknown")
        pivot = (
            prepared.pivot_table(
                index="publication_year",
                columns="language",
                aggfunc="size",
                fill_value=0,
            )
            .sort_index()
            .reset_index()
        )
        pivot["publication_year"] = pivot["publication_year"].astype(int)

        language_count = max(len(pivot.columns) - 1, 0)
        summary = (
            f"Analyzed {len(pivot)} years across {language_count} languages "
            "for year-wise language trends."
        )
        return AnalysisResult(title=self.name, data=pivot, summary=summary)
