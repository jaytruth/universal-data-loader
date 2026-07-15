"""
Loader result returned by every data loader.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from models.validation_report import ValidationReport


@dataclass(slots=True)
class LoaderResult:
    """
    Final result returned after loading data.
    """

    rows: list[list[str]]

    headers: list[str]

    file_path: str

    encoding: str

    delimiter: str

    row_count: int

    column_count: int

    file_size_bytes: int

    load_duration_seconds: float

    validation_report: ValidationReport

    warnings: list[str] = field(default_factory=list)

    metadata: dict[str, str] = field(default_factory=dict)

    @property
    def success(self) -> bool:
        return self.validation_report.is_valid