from __future__ import annotations

import pandas as pd


class DataProcessor:
    """Clean and normalize loaded dataset values."""

    REQUIRED_COLUMNS = {
        "title",
        "author",
        "publisher",
        "language",
        "publication_year",
        "isbn",
    }

    def clean_data(self, data: pd.DataFrame) -> pd.DataFrame:
        """Apply data cleaning steps and return a transformed copy."""

        self._validate_columns(data)
        cleaned = data.copy()

        cleaned = self._strip_text_columns(cleaned)
        cleaned = cleaned.replace(r"^\s*$", pd.NA, regex=True)
        cleaned["publication_year"] = pd.to_numeric(
            cleaned["publication_year"], errors="coerce"
        ).astype("Int64")

        for column in ("title", "author", "publisher", "language"):
            cleaned[column] = cleaned[column].fillna("Unknown")

        return cleaned

    def _validate_columns(self, data: pd.DataFrame) -> None:
        missing_columns = self.REQUIRED_COLUMNS - set(data.columns)
        if missing_columns:
            ordered = ", ".join(sorted(missing_columns))
            raise ValueError(f"Dataset is missing required columns: {ordered}")

    def _strip_text_columns(self, data: pd.DataFrame) -> pd.DataFrame:
        for column in data.columns:
            if pd.api.types.is_object_dtype(data[column]) or pd.api.types.is_string_dtype(
                data[column]
            ):
                data[column] = data[column].astype("string").str.strip()
        return data
