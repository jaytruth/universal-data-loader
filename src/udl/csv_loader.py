import pandas as pd

from .exceptions import FileReadError
from .logger import get_logger

logger = get_logger(__name__)


def load_csv(file_path: str) -> pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.

    Args:
        file_path: Path to a validated CSV file.

    Returns:
        pandas.DataFrame
    """

    try:

        df = pd.read_csv(file_path)

        logger.info(
            "Loaded CSV '%s' | Rows=%d | Columns=%d",
            file_path,
            len(df),
            len(df.columns),
        )

        return df

    except Exception as e:
        logger.error("Failed to load CSV '%s': %s", file_path, e)

        raise FileReadError(str(e)) from e