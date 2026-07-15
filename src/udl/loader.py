from pathlib import Path

import pandas as pd

from .csv_loader import load_csv
from .validator import validate_file


class UniversalDataLoader:
    """
    Public interface for loading supported data files.
    """

    def load(self, file_path: str) -> pd.DataFrame:
        """
        Validate and load a data file.

        Args:
            file_path: Path to the input file.

        Returns:
            pandas.DataFrame
        """

        validated_path: Path = validate_file(file_path)

        return load_csv(str(validated_path))