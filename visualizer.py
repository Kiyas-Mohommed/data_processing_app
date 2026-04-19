from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


class Visualizer:
    """Create and save matplotlib charts for analysis outputs."""

    def __init__(self, output_dir: str = "outputs", show_plots: bool = True) -> None:
        self._output_dir = Path(output_dir)
        self._output_dir.mkdir(parents=True, exist_ok=True)
        self._show_plots = show_plots

    @property
    def output_dir(self) -> Path:
        return self._output_dir

    def plot_publication_trends(self, trend_data: pd.DataFrame) -> Path | None:
        if trend_data.empty:
            return None

        figure, axis = plt.subplots(figsize=(10, 5))
        axis.plot(
            trend_data["publication_year"],
            trend_data["book_count"],
            marker="o",
            linewidth=2,
        )
        axis.set_title("Publication Trends (Books Per Year)")
        axis.set_xlabel("Publication Year")
        axis.set_ylabel("Books")
        axis.grid(alpha=0.3)
        return self._save_and_show(figure, "publication_trends.png")

    def plot_top_authors(self, author_data: pd.DataFrame) -> Path | None:
        if author_data.empty:
            return None

        figure, axis = plt.subplots(figsize=(10, 5))
        axis.bar(author_data["author"], author_data["book_count"], color="#2E86AB")
        axis.set_title("Top 5 Authors")
        axis.set_xlabel("Author")
        axis.set_ylabel("Books")
        axis.tick_params(axis="x", rotation=25)
        return self._save_and_show(figure, "top_authors.png")

    def plot_language_distribution(self, language_data: pd.DataFrame) -> Path | None:
        if language_data.empty:
            return None

        figure, axis = plt.subplots(figsize=(8, 8))
        axis.pie(
            language_data["book_count"],
            labels=language_data["language"],
            autopct="%1.1f%%",
            startangle=140,
        )
        axis.set_title("Language Distribution")
        axis.axis("equal")
        return self._save_and_show(figure, "language_distribution.png")

    def plot_publishers(self, publisher_data: pd.DataFrame) -> Path | None:
        if publisher_data.empty:
            return None

        plot_data = publisher_data.head(10)
        figure, axis = plt.subplots(figsize=(12, 6))
        axis.bar(plot_data["publisher"], plot_data["book_count"], color="#4CAF50")
        axis.set_title("Top 10 Publishers by Book Count")
        axis.set_xlabel("Publisher")
        axis.set_ylabel("Books")
        axis.tick_params(axis="x", rotation=40)
        return self._save_and_show(figure, "publisher_analysis.png")

    def plot_year_language(self, year_language_data: pd.DataFrame) -> Path | None:
        if year_language_data.empty or len(year_language_data.columns) <= 1:
            return None

        figure, axis = plt.subplots(figsize=(12, 6))
        years = year_language_data["publication_year"]
        for column in year_language_data.columns:
            if column == "publication_year":
                continue
            axis.plot(years, year_language_data[column], marker="o", label=column)

        axis.set_title("Books Per Year by Language")
        axis.set_xlabel("Publication Year")
        axis.set_ylabel("Books")
        axis.grid(alpha=0.3)
        axis.legend()
        return self._save_and_show(figure, "year_language_analysis.png")

    def _save_and_show(self, figure: plt.Figure, file_name: str) -> Path:
        output_path = self._output_dir / file_name
        figure.tight_layout()
        figure.savefig(output_path, dpi=150)

        backend_name = plt.get_backend().lower()
        if self._show_plots and "agg" not in backend_name:
            plt.show()

        plt.close(figure)
        return output_path
