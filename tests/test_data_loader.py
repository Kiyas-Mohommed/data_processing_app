from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from data_loader import DataLoader, DatasetFileNotFoundError, MissingRequiredColumnsError


def test_load_data_maps_alias_columns(tmp_path: Path) -> None:
    source = pd.DataFrame(
        {
            "book": ["Book One"],
            "author": ["Author One"],
            "book publisher": ["Publisher One"],
            "language": ["English"],
            "publication date": ["2023"],
            "ISBN": ["1234567890"],
        }
    )
    csv_file = tmp_path / "sample.csv"
    source.to_csv(csv_file, index=False)

    loaded = DataLoader(str(csv_file)).load_data()

    assert list(loaded.columns) == DataLoader.REQUIRED_COLUMNS
    assert loaded.loc[0, "title"] == "Book One"
    assert loaded.loc[0, "publication_year"] == "2023"


def test_load_data_raises_for_missing_file(tmp_path: Path) -> None:
    missing_path = tmp_path / "not_found.csv"

    with pytest.raises(DatasetFileNotFoundError):
        DataLoader(str(missing_path)).load_data()


def test_load_data_raises_for_missing_required_columns(tmp_path: Path) -> None:
    source = pd.DataFrame(
        {
            "book": ["Book One"],
            "author": ["Author One"],
            "language": ["English"],
        }
    )
    csv_file = tmp_path / "invalid.csv"
    source.to_csv(csv_file, index=False)

    with pytest.raises(MissingRequiredColumnsError) as error:
        DataLoader(str(csv_file)).load_data()

    assert "publisher" in error.value.missing_columns
    assert "publication_year" in error.value.missing_columns
    assert "isbn" in error.value.missing_columns
