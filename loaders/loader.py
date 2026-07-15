"""
Abstract loader interface for the Universal Data Loader.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from models.loader_result import LoaderResult


class Loader(ABC):
    """
    Base interface implemented by every loader.
    """

    @abstractmethod
    def load(
        self,
        file_path: str | Path,
    ) -> LoaderResult:
        """
        Load data from a source.

        Parameters
        ----------
        file_path:
            Path to the data source.

        Returns
        -------
        LoaderResult
            Loaded data and metadata.
        """
        raise NotImplementedError