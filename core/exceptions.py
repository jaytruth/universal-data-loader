"""
Production exception hierarchy for the Universal Data Loader.

All exceptions raised by the project inherit from DataLoaderError.
"""

from __future__ import annotations


class DataLoaderError(Exception):
    """
    Base exception for the entire Universal Data Loader.
    """

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


# ============================================================
# File Exceptions
# ============================================================

class FileError(DataLoaderError):
    """Base class for all file-related errors."""


class FileNotFoundDataError(FileError):
    """Raised when the input file does not exist."""


class FilePermissionError(FileError):
    """Raised when the file cannot be accessed."""


class EmptyFileError(FileError):
    """Raised when the input file is empty."""


class FileSizeLimitExceededError(FileError):
    """Raised when the file exceeds the configured size limit."""


class UnsupportedFileExtensionError(FileError):
    """Raised when an unsupported file type is provided."""


# ============================================================
# CSV Exceptions
# ============================================================

class CSVError(DataLoaderError):
    """Base class for CSV-specific exceptions."""


class CSVParsingError(CSVError):
    """Raised when the CSV parser encounters malformed input."""


class CSVEncodingError(CSVError):
    """Raised when the CSV encoding is unsupported or invalid."""


class CSVDelimiterError(CSVError):
    """Raised when an invalid delimiter is encountered."""


class CSVQuoteError(CSVError):
    """Raised when quoting rules are violated."""


# ============================================================
# Validation Exceptions
# ============================================================

class ValidationError(DataLoaderError):
    """Base class for validation failures."""


class HeaderValidationError(ValidationError):
    """Raised when header validation fails."""


class MissingHeaderError(HeaderValidationError):
    """Raised when required headers are missing."""


class DuplicateHeaderError(HeaderValidationError):
    """Raised when duplicate headers are detected."""


class SchemaValidationError(ValidationError):
    """Raised when the schema is invalid."""


class RowValidationError(ValidationError):
    """Raised when row validation fails."""


class ColumnCountMismatchError(RowValidationError):
    """Raised when row column counts are inconsistent."""


class MissingValueError(RowValidationError):
    """Raised when required values are missing."""


class InvalidDataTypeError(RowValidationError):
    """Raised when a value has an invalid type."""


class DuplicateRowError(RowValidationError):
    """Raised when duplicate rows are detected."""


# ============================================================
# Security Exceptions
# ============================================================

class SecurityError(DataLoaderError):
    """Base class for security violations."""


class InvalidPathError(SecurityError):
    """Raised when a path fails validation."""


class CSVInjectionError(SecurityError):
    """Raised when CSV injection is detected."""


# ============================================================
# Configuration Exceptions
# ============================================================

class ConfigurationError(DataLoaderError):
    """Raised when application configuration is invalid."""


# ============================================================
# Runtime Exceptions
# ============================================================

class RuntimeDataLoaderError(DataLoaderError):
    """Base class for runtime failures."""


class LoaderTimeoutError(RuntimeDataLoaderError):
    """Raised when loading exceeds allowed execution time."""


class ResourceLimitExceededError(RuntimeDataLoaderError):
    """Raised when configured resource limits are exceeded."""

