from __future__ import annotations
from pathlib import Path
from config.settings import settings
import logging
from logging.handlers import RotatingFileHandler


class LoggerFactory:
    _logger = logging.Logger | None  = None

    @classmethod
    def get_logger(cls) ->logging.Logger:
        if cls._logger is not None:
            return cls._logger
        logger = logging.getLogger("Universal-data-Loader")
        logger.setLevel(
            getattr(logging,settings.log_level.upper())

        )
        logger.propagate = False
        if logger.handlers:
            cls._logger = logger
            return logger
        log_path = Path(settings.log_file)
        log_path.parent.mkdir(parents=True,exist_ok = True)
        formatter = logging.Formatter(
            fmt=(
                "%(asctime)s | "
                "%(levelname)-8s | "
                "%(name)s | "
                "%(filename)s:%(lineno)d | "
                "%(message)s"
            ),
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        if settings.log_to_file:
            file_handler = RotatingFileHandler(
                filename = settings.log_file,
                maxBytes=10*1024*1024,
                backupCount=5,
                encoding = "utf-8"
            )
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
        cls._logger = logger
        return logger
logger = LoggerFactory.get_logger()