"""
Universal Data Loader.

A production-ready data loading framework for AI and Data Engineering.
"""

from .loaders import CSVLoader, Loader
from .models import LoaderResult, ValidationReport

__version__ = "0.1.0"

__all__ = [
    "CSVLoader",
    "Loader",
    "LoaderResult",
    "ValidationReport",
]