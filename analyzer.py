from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

import pandas as pd


@dataclass
class AnalysisResult:
    """Standard result container returned by every analyzer."""

    title: str
    data: pd.DataFrame
    summary: str
    metadata: dict[str, Any] = field(default_factory=dict)


class Analyzer(ABC):
    """Base strategy interface for all analyzers."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable analyzer name."""

    @property
    def chart_key(self) -> str | None:
        """Visualization key used by the CLI to dispatch plots."""

        return None

    @abstractmethod
    def analyze(self, data: pd.DataFrame) -> AnalysisResult:
        """Execute analysis using the provided dataset."""
