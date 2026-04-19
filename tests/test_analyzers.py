from __future__ import annotations

import pandas as pd
import pytest

from analyzers import (
    AuthorAnalyzer,
    LanguageAnalyzer,
    MissingISBNAnalyzer,
    PublicationTrendAnalyzer,
    PublisherAnalyzer,
    YearLanguageAnalyzer,
)
from data_processor import DataProcessor


@pytest.fixture
def sample_data() -> pd.DataFrame:
    raw = pd.DataFrame(
        {
            "title": ["Book 1", "Book 2", "Book 3", "Book 4"],
            "author": ["Author A", "Author A", "Author B", "Author C"],
            "publisher": ["Pub 1", "Pub 2", "Pub 1", "Pub 3"],
            "language": ["English", "French", "English", "English"],
            "publication_year": ["2020", "2021", "2021", None],
            "isbn": ["111", "", None, "444"],
        }
    )
    return DataProcessor().clean_data(raw)


def test_publication_trend_analyzer(sample_data: pd.DataFrame) -> None:
    result = PublicationTrendAnalyzer().analyze(sample_data)

    assert list(result.data["publication_year"]) == [2020, 2021]
    assert list(result.data["book_count"]) == [1, 2]


def test_author_analyzer(sample_data: pd.DataFrame) -> None:
    result = AuthorAnalyzer().analyze(sample_data)

    assert result.data.iloc[0]["author"] == "Author A"
    assert int(result.data.iloc[0]["book_count"]) == 2


def test_language_analyzer_percentage(sample_data: pd.DataFrame) -> None:
    result = LanguageAnalyzer().analyze(sample_data)

    assert result.data["percentage"].sum() == pytest.approx(100.0, abs=0.01)


def test_publisher_analyzer(sample_data: pd.DataFrame) -> None:
    result = PublisherAnalyzer().analyze(sample_data)

    assert result.data.iloc[0]["publisher"] == "Pub 1"
    assert int(result.data.iloc[0]["book_count"]) == 2


def test_missing_isbn_analyzer(sample_data: pd.DataFrame) -> None:
    result = MissingISBNAnalyzer().analyze(sample_data)

    assert int(result.data.loc[0, "missing_isbn_count"]) == 2
    assert float(result.data.loc[0, "missing_isbn_percentage"]) == pytest.approx(50.0)


def test_year_language_analyzer(sample_data: pd.DataFrame) -> None:
    result = YearLanguageAnalyzer().analyze(sample_data)

    assert "publication_year" in result.data.columns
    assert "English" in result.data.columns
    assert "French" in result.data.columns


@pytest.mark.parametrize(
    "analyzer",
    [
        PublicationTrendAnalyzer(),
        AuthorAnalyzer(),
        LanguageAnalyzer(),
        PublisherAnalyzer(),
        MissingISBNAnalyzer(),
        YearLanguageAnalyzer(),
    ],
)
def test_all_analyzers_handle_empty_dataset(analyzer) -> None:
    empty = pd.DataFrame(
        columns=["title", "author", "publisher", "language", "publication_year", "isbn"]
    )

    result = analyzer.analyze(empty)

    assert result.title
    assert isinstance(result.summary, str)
    assert isinstance(result.data, pd.DataFrame)
