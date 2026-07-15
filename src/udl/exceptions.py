class UniversalDataLoaderError(Exception):
    """Base exception for the Universal Data Loader."""
    pass


class FileValidationError(UniversalDataLoaderError):
    """Raised when file validation fails."""
    pass


class EmptyFileError(UniversalDataLoaderError):
    """Raised when a file exists but contains no data."""
    pass


class UnsupportedFormatError(UniversalDataLoaderError):
    """Raised when the file format is not supported."""
    pass


class FileReadError(UniversalDataLoaderError):
    """Raised when a file cannot be read."""
    pass


class DataValidationError(UniversalDataLoaderError):
    """Raised when loaded data fails validation."""
    pass