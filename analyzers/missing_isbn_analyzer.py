from __future__ import annotations

import pandas as pd

from analyzer import AnalysisResult, Analyzer


class MissingISBNAnalyzer(Analyzer):
    @property
    def name(self) -> str:
        return "Missing ISBN Analysis"

    def analyze(self, data: pd.DataFrame) -> AnalysisResult:
        if data.empty:
            empty_result = pd.DataFrame(
                [
                    {
                        "total_books": 0,
                        "missing_isbn_count": 0,
                        "missing_isbn_percentage": 0.0,
                    }
                ]
            )
            return AnalysisResult(
                title=self.name,
                data=empty_result,
                summary="Dataset is empty. Missing ISBN metrics default to zero.",
            )

        isbn_values = data["isbn"].astype("string")
        missing_mask = isbn_values.isna() | isbn_values.str.strip().eq("")
        missing_count = int(missing_mask.sum())
        total_count = int(len(data))
        missing_percentage = round((missing_count / total_count) * 100, 2) if total_count else 0.0

        metrics = pd.DataFrame(
            [
                {
                    "total_books": total_count,
                    "missing_isbn_count": missing_count,
                    "missing_isbn_percentage": missing_percentage,
                }
            ]
        )

        summary = (
            f"Missing ISBN entries: {missing_count}/{total_count} "
            f"({missing_percentage}%)."
        )
        return AnalysisResult(title=self.name, data=metrics, summary=summary)
