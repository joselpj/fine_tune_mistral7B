import logging
import sys
from pathlib import Path
from .paths import get_project_root


def get_logger(name: str) -> logging.Logger:
    """
    Configure and return a standard logger for the project.

    Logs are printed to the console **and** persisted in ``logs/pipeline.log``
    (relative to the project root).  The log format includes timestamp, level,
    and the originating module name for easy debugging.

    Parameters
    ----------
    name : str
        Logger name, typically ``__name__`` from the calling module.
    """
    logger = logging.getLogger(name)

    if not logger.hasHandlers():
        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - [%(name)s] - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # File handler
        root = get_project_root()
        logs_dir = root / "logs"
        logs_dir.mkdir(parents=True, exist_ok=True)

        file_handler = logging.FileHandler(
            logs_dir / "pipeline.log", mode="a", encoding="utf-8"
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger