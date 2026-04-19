from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import pandas as pd

from analyzer import AnalysisResult, Analyzer
from analyzers import (
    AuthorAnalyzer,
    LanguageAnalyzer,
    MissingISBNAnalyzer,
    PublicationTrendAnalyzer,
    PublisherAnalyzer,
    YearLanguageAnalyzer,
)
from data_loader import (
    DataLoader,
    DataLoaderError,
    DatasetFileNotFoundError,
    MissingRequiredColumnsError,
)
from data_processor import DataProcessor
from visualizer import Visualizer


@dataclass(frozen=True)
class MenuOption:
    label: str
    analyzer: Analyzer
    plotter: Callable[[pd.DataFrame], Path | None] | None = None


class DreamBookShopCLI:
    """CLI application for Dream Book Shop analytics."""

    def __init__(self, dataset_path: Path) -> None:
        self._loader = DataLoader(str(dataset_path))
        self._processor = DataProcessor()
        self._visualizer = Visualizer(output_dir="outputs", show_plots=True)
        self._data = pd.DataFrame()

        self._menu_options: dict[str, MenuOption] = {
            "1": MenuOption(
                label="Publication Trends",
                analyzer=PublicationTrendAnalyzer(),
                plotter=self._visualizer.plot_publication_trends,
            ),
            "2": MenuOption(
                label="Top Authors",
                analyzer=AuthorAnalyzer(),
                plotter=self._visualizer.plot_top_authors,
            ),
            "3": MenuOption(
                label="Language Distribution",
                analyzer=LanguageAnalyzer(),
                plotter=self._visualizer.plot_language_distribution,
            ),
            "4": MenuOption(
                label="Publisher Analysis",
                analyzer=PublisherAnalyzer(),
                plotter=self._visualizer.plot_publishers,
            ),
            "5": MenuOption(
                label="Missing ISBN Analysis",
                analyzer=MissingISBNAnalyzer(),
                plotter=None,
            ),
            "6": MenuOption(
                label="Year-wise Language Analysis",
                analyzer=YearLanguageAnalyzer(),
                plotter=self._visualizer.plot_year_language,
            ),
        }

    def run(self) -> None:
        if not self._initialize_data():
            return

        while True:
            self._print_menu()
            choice = input("Select an option (1-7): ").strip()

            if choice == "7":
                print("Exiting Dream Book Shop analytics. Goodbye!")
                break

            menu_option = self._menu_options.get(choice)
            if menu_option is None:
                print("Invalid option. Please select a number between 1 and 7.\n")
                continue

            self._execute(menu_option)

    def _initialize_data(self) -> bool:
        try:
            raw_data = self._loader.load_data()
            self._data = self._processor.clean_data(raw_data)
        except DatasetFileNotFoundError as error:
            print(f"Error: {error}")
            return False
        except MissingRequiredColumnsError as error:
            print(f"Error: {error}")
            return False
        except DataLoaderError as error:
            print(f"Error: {error}")
            return False
        except ValueError as error:
            print(f"Error while cleaning data: {error}")
            return False

        print(f"Loaded {len(self._data)} records successfully.\n")
        return True

    def _execute(self, menu_option: MenuOption) -> None:
        try:
            result = menu_option.analyzer.analyze(self._data)
        except Exception as error:  # noqa: BLE001
            print(f"Analysis failed: {error}\n")
            return

        self._print_result(result)

        if menu_option.plotter is None:
            return

        try:
            chart_path = menu_option.plotter(result.data)
            if chart_path is not None:
                print(f"Chart saved to: {chart_path}\n")
        except Exception as error:  # noqa: BLE001
            print(f"Could not generate chart: {error}\n")

    def _print_result(self, result: AnalysisResult) -> None:
        print(f"\n=== {result.title} ===")
        print(result.summary)

        if result.data.empty:
            print("No data to display.\n")
            return

        if len(result.data) > 20:
            print(result.data.head(20).to_string(index=False))
            print(f"... showing first 20 rows out of {len(result.data)}.\n")
            return

        print(result.data.to_string(index=False))
        print()

    def _print_menu(self) -> None:
        print("Dream Book Shop Data Processing Menu")
        print("1. Publication Trends")
        print("2. Top Authors")
        print("3. Language Distribution")
        print("4. Publisher Analysis")
        print("5. Missing ISBN Analysis")
        print("6. Year-wise Language Analysis")
        print("7. Exit")


def main() -> None:
    project_root = Path(__file__).resolve().parent
    dataset_path = project_root / "Dataset Books.csv"
    app = DreamBookShopCLI(dataset_path=dataset_path)
    app.run()


if __name__ == "__main__":
    main()
