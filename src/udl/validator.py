from pathlib import Path

from .exceptions import (
    EmptyFileError,
    FileValidationError,
    UnsupportedFormatError,
)


SUPPORTED_EXTENSIONS = {".csv"}


def validate_file(file_path: str) -> Path:
    """
    Validate a file before loading.

    Returns:
        Path: Validated file path.

    Raises:
        FileValidationError
        UnsupportedFormatError
        EmptyFileError
    """

    path = Path(file_path)

    if not path.exists():
        raise FileValidationError(f"File does not exist: {file_path}")

    if not path.is_file():
        raise FileValidationError(f"Not a file: {file_path}")

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise UnsupportedFormatError(
            f"Unsupported file format: {path.suffix}"
        )

    if not path.stat().st_size:
        raise EmptyFileError(f"File is empty: {file_path}")

    return path