"""
Production CSV Loader.
"""

from __future__ import annotations

import csv
import time
from pathlib import Path

from config.settings import settings
from core.logger import logger
from core.validator import Validator
from models.loader_result import LoaderResult
from models.validation_report import ValidationReport


class CSVLoader:
    """
    Production CSV loader.
    """

    def load(self, file_path: str | Path) -> LoaderResult:
        """
        Load a CSV file.
        """

        start_time = time.perf_counter()

        path = Path(file_path)

        logger.info("Starting CSV loading: %s", path)

        Validator.validate_file(path)

        report = ValidationReport()

        headers, rows = self._read_csv(path, report)

        duration = time.perf_counter() - start_time

        logger.info(
            "CSV loaded successfully in %.3f seconds.",
            duration,
        )

        return LoaderResult(
            rows=rows,
            headers=headers,
            file_path=str(path),
            encoding=settings.default_encoding,
            delimiter=settings.delimiter,
            row_count=len(rows),
            column_count=len(headers),
            file_size_bytes=path.stat().st_size,
            load_duration_seconds=duration,
            validation_report=report,
        )

    def _read_csv(
        self,
        path: Path,
        report: ValidationReport,
    ) -> tuple[list[str], list[list[str]]]:
        """
        Read CSV contents.
        """

        rows: list[list[str]] = []

        with path.open(
            "r",
            encoding=settings.default_encoding,
            newline="",
        ) as file:

            reader = csv.reader(
                file,
                delimiter=settings.delimiter,
                quotechar=settings.quotechar,
                escapechar=settings.escapechar,
                skipinitialspace=settings.skip_initial_space,
                strict=settings.strict_parsing,
            )

            try:
                headers = next(reader)

            except StopIteration:
                headers = []
                report.add_error("CSV contains no rows.")
                return headers, rows

            report.rows_checked += 1

            for row in reader:

                report.rows_checked += 1

                rows.append(row)

        return headers, rows