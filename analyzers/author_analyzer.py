from __future__ import annotations

import pandas as pd

from analyzer import AnalysisResult, Analyzer


class AuthorAnalyzer(Analyzer):
    @property
    def name(self) -> str:
        return "Top 5 Authors"

    @property
    def chart_key(self) -> str:
        return "top_authors"

    def analyze(self, data: pd.DataFrame) -> AnalysisResult:
        empty_result = pd.DataFrame(columns=["author", "book_count"])
        if data.empty:
            return AnalysisResult(
                title=self.name,
                data=empty_result,
                summary="Dataset is empty. No author statistics are available.",
            )

        authors = data["author"].fillna("Unknown")
        top_authors = (
            authors.value_counts(dropna=False)
            .head(5)
            .rename_axis("author")
            .reset_index(name="book_count")
        )

        if top_authors.empty:
            summary = "No author values were available to analyze."
        else:
            leader = top_authors.iloc[0]
            summary = (
                f"Top author: {leader['author']} with {int(leader['book_count'])} books. "
                f"Showing {len(top_authors)} author entries."
            )

        return AnalysisResult(title=self.name, data=top_authors, summary=summary)
