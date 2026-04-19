from __future__ import annotations

from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")

from visualizer import Visualizer


def test_visualizer_creates_output_files(tmp_path: Path) -> None:
    visualizer = Visualizer(output_dir=str(tmp_path), show_plots=False)

    publication = pd.DataFrame(
        {
            "publication_year": [2020, 2021, 2022],
            "book_count": [5, 8, 7],
        }
    )
    authors = pd.DataFrame(
        {
            "author": ["A", "B", "C"],
            "book_count": [10, 8, 6],
        }
    )
    languages = pd.DataFrame(
        {
            "language": ["English", "French"],
            "book_count": [70, 30],
            "percentage": [70.0, 30.0],
        }
    )
    publishers = pd.DataFrame(
        {
            "publisher": ["P1", "P2", "P3"],
            "book_count": [12, 9, 3],
        }
    )
    year_language = pd.DataFrame(
        {
            "publication_year": [2020, 2021, 2022],
            "English": [4, 5, 6],
            "French": [1, 2, 1],
        }
    )

    files = [
        visualizer.plot_publication_trends(publication),
        visualizer.plot_top_authors(authors),
        visualizer.plot_language_distribution(languages),
        visualizer.plot_publishers(publishers),
        visualizer.plot_year_language(year_language),
    ]

    for chart_file in files:
        assert chart_file is not None
        assert chart_file.exists()
