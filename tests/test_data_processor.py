from __future__ import annotations

import pandas as pd
import pytest

from data_processor import DataProcessor


def _raw_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "title": ["  Book A  ", ""],
            "author": [" Author A", None],
            "publisher": ["Publisher A  ", ""],
            "language": [" English ", None],
            "publication_year": ["2020", "invalid_year"],
            "isbn": [" 12345 ", ""],
        }
    )


def test_clean_data_normalizes_missing_and_whitespace() -> None:
    processor = DataProcessor()

    cleaned = processor.clean_data(_raw_data())

    assert cleaned.loc[0, "title"] == "Book A"
    assert cleaned.loc[1, "title"] == "Unknown"
    assert cleaned.loc[1, "author"] == "Unknown"
    assert cleaned.loc[1, "publisher"] == "Unknown"
    assert cleaned.loc[1, "language"] == "Unknown"
    assert pd.isna(cleaned.loc[1, "isbn"])


def test_clean_data_converts_publication_year_to_nullable_int() -> None:
    processor = DataProcessor()

    cleaned = processor.clean_data(_raw_data())

    assert str(cleaned["publication_year"].dtype) == "Int64"
    assert cleaned.loc[0, "publication_year"] == 2020
    assert pd.isna(cleaned.loc[1, "publication_year"])


def test_clean_data_raises_for_missing_columns() -> None:
    processor = DataProcessor()
    invalid = pd.DataFrame({"title": ["Book"]})

    with pytest.raises(ValueError):
        processor.clean_data(invalid)


def test_clean_data_handles_empty_dataset() -> None:
    processor = DataProcessor()
    empty = pd.DataFrame(
        columns=["title", "author", "publisher", "language", "publication_year", "isbn"]
    )

    cleaned = processor.clean_data(empty)

    assert cleaned.empty
    assert list(cleaned.columns) == [
        "title",
        "author",
        "publisher",
        "language",
        "publication_year",
        "isbn",
    ]
