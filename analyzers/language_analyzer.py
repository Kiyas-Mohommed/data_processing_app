from __future__ import annotations

import pandas as pd

from analyzer import AnalysisResult, Analyzer


class LanguageAnalyzer(Analyzer):
    @property
    def name(self) -> str:
        return "Language Distribution"

    @property
    def chart_key(self) -> str:
        return "language_distribution"

    def analyze(self, data: pd.DataFrame) -> AnalysisResult:
        empty_result = pd.DataFrame(columns=["language", "book_count", "percentage"])
        if data.empty:
            return AnalysisResult(
                title=self.name,
                data=empty_result,
                summary="Dataset is empty. No language distribution can be calculated.",
            )

        languages = data["language"].fillna("Unknown")
        counts = languages.value_counts(dropna=False)

        if counts.empty:
            return AnalysisResult(
                title=self.name,
                data=empty_result,
                summary="No language values were found in the dataset.",
            )

        percentages = (counts / counts.sum() * 100).round(2)
        distribution = pd.DataFrame(
            {
                "language": counts.index,
                "book_count": counts.values,
                "percentage": percentages.values,
            }
        )

        dominant = distribution.iloc[0]
        summary = (
            f"Detected {len(distribution)} languages. Dominant language: "
            f"{dominant['language']} ({dominant['percentage']}%)."
        )

        return AnalysisResult(title=self.name, data=distribution, summary=summary)
