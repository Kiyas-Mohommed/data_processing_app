from __future__ import annotations

from pathlib import Path

import pandas as pd


class DataLoaderError(Exception):
    """Base exception raised for loader-related failures."""


class DatasetFileNotFoundError(DataLoaderError):
    """Raised when the dataset path does not exist."""


class MissingRequiredColumnsError(DataLoaderError):
    """Raised when required logical columns are missing."""

    def __init__(self, missing_columns: list[str]) -> None:
        self.missing_columns = missing_columns
        message = f"Missing required columns: {', '.join(missing_columns)}"
        super().__init__(message)


class DataLoader:
    """Load CSV data and normalize source headers to canonical names."""

    REQUIRED_COLUMNS = [
        "title",
        "author",
        "publisher",
        "language",
        "publication_year",
        "isbn",
    ]

    COLUMN_ALIASES = {
        "title": ["title", "book"],
        "author": ["author"],
        "publisher": ["publisher", "book publisher"],
        "language": ["language"],
        "publication_year": ["publication_year", "publication year", "publication date"],
        "isbn": ["isbn", "ISBN"],
    }

    def __init__(self, file_path: str) -> None:
        self._file_path = Path(file_path)

    def load_data(self) -> pd.DataFrame:
        """Load CSV data and return only canonical required columns."""

        if not self._file_path.exists():
            raise DatasetFileNotFoundError(f"Dataset file not found: {self._file_path}")

        try:
            data = pd.read_csv(self._file_path, dtype=str)
        except pd.errors.EmptyDataError:
            return pd.DataFrame(columns=self.REQUIRED_COLUMNS)
        except pd.errors.ParserError as error:
            raise DataLoaderError(f"Failed to parse CSV file: {error}") from error

        data.columns = [str(column).strip() for column in data.columns]

        rename_map = self._build_rename_map(list(data.columns))
        missing = [column for column in self.REQUIRED_COLUMNS if column not in rename_map.values()]
        if missing:
            raise MissingRequiredColumnsError(missing)

        standardized = data.rename(columns=rename_map)
        return standardized[self.REQUIRED_COLUMNS].copy()

    def _build_rename_map(self, source_columns: list[str]) -> dict[str, str]:
        normalized = {column.strip().lower(): column for column in source_columns}
        rename_map: dict[str, str] = {}

        for canonical, aliases in self.COLUMN_ALIASES.items():
            for alias in aliases:
                key = alias.strip().lower()
                if key in normalized:
                    rename_map[normalized[key]] = canonical
                    break

        return rename_map
