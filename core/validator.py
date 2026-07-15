"""
Production validation utilities for the Universal Data Loader.
"""

from __future__ import annotations

from pathlib import Path

from config.settings import settings
from core.exceptions import (
    EmptyFileError,
    FileNotFoundDataError,
    FilePermissionError,
    FileSizeLimitExceededError,
    InvalidPathError,
    UnsupportedFileExtensionError,
)
from core.logger import logger


class Validator:
    """
    Generic validation engine used by all loaders.
    """

    @staticmethod
    def validate_path(file_path: Path) -> None:
        """
        Validate the provided path.
        """

        logger.debug("Validating file path: %s", file_path)

        if settings.enable_path_validation:

            if not file_path.exists():
                logger.error("File does not exist: %s", file_path)
                raise FileNotFoundDataError(
                    f"File '{file_path}' does not exist."
                )

            if not file_path.is_file():
                logger.error("Path is not a file: %s", file_path)
                raise InvalidPathError(
                    f"'{file_path}' is not a valid file."
                )

    @staticmethod
    def validate_permissions(file_path: Path) -> None:
        """
        Ensure the file is readable.
        """

        logger.debug("Checking file permissions.")

        try:
            with file_path.open("rb"):
                pass

        except PermissionError as exc:
            logger.exception("Permission denied.")
            raise FilePermissionError(
                f"Cannot access '{file_path}'."
            ) from exc

    @staticmethod
    def validate_extension(file_path: Path) -> None:
        """
        Validate file extension.
        """

        extension = file_path.suffix.lower()

        logger.debug("Detected extension: %s", extension)

        if extension not in settings.allowed_extensions:
            logger.error("Unsupported extension: %s", extension)

            raise UnsupportedFileExtensionError(
                f"Unsupported extension '{extension}'."
            )

    @staticmethod
    def validate_size(file_path: Path) -> None:
        """
        Validate file size.
        """

        size_mb = file_path.stat().st_size / (1024 * 1024)

        logger.debug("File size: %.2f MB", size_mb)

        if size_mb == 0:
            logger.error("Empty file.")
            raise EmptyFileError("File is empty.")

        if size_mb > settings.max_file_size_mb:
            logger.error("File exceeds configured size limit.")

            raise FileSizeLimitExceededError(
                f"Maximum allowed size is "
                f"{settings.max_file_size_mb} MB."
            )

    @staticmethod
    def validate_file(file_path: Path) -> None:
        """
        Execute all generic file validations.
        """

        logger.info("Starting generic file validation.")

        Validator.validate_path(file_path)

        Validator.validate_permissions(file_path)

        Validator.validate_extension(file_path)

        Validator.validate_size(file_path)

        logger.info("Generic file validation completed successfully.")