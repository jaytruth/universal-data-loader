from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class CSVSettings:
    """
    Configuration for CSV ingestion.
    """

    # ==========================
    # File Settings
    # ==========================

    allowed_extensions: tuple[str, ...] = (".csv",)

    default_encoding: str = "utf-8"

    fallback_encodings: tuple[str, ...] = (
        "utf-8-sig",
        "utf-16",
        "latin-1",
    )

    # ==========================
    # File Limits
    # ==========================

    max_file_size_mb: int = 500

    max_columns: int = 500

    max_row_length: int = 100_000

    max_header_length: int = 200

    # ==========================
    # CSV Parsing
    # ==========================

    delimiter: str = ","

    quotechar: str = '"'

    escapechar: str | None = None

    skip_initial_space: bool = True

    strict_parsing: bool = True

    # ==========================
    # Validation
    # ==========================

    require_header: bool = True

    allow_duplicate_headers: bool = False

    allow_duplicate_rows: bool = True

    allow_missing_values: bool = True

    validate_row_length: bool = True

    # ==========================
    # Logging
    # ==========================

    log_level: str = "INFO"

    log_to_file: bool = True

    log_file: str = "logs/data_loader.log"

    # ==========================
    # Performance
    # ==========================

    chunk_size: int = 10_000

    buffer_size: int = 8 * 1024

    # ==========================
    # Security
    # ==========================

    enable_path_validation: bool = True

    enable_csv_injection_check: bool = True

    max_upload_size_mb: int = 500

    # ==========================
    # Future Features
    # ==========================

    enable_statistics: bool = True

    enable_profiling: bool = False

    enable_progress_logging: bool = True

settings = CSVSettings()