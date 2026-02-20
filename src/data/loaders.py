"""Standard data loading patterns."""
from pathlib import Path
from typing import Any


class DataLoader:
    """Load data from various sources."""

    @staticmethod
    def load_csv(path: str) -> Any:
        """Load CSV file."""
        import pandas as pd
        return pd.read_csv(path)

    @staticmethod
    def load_json(path: str) -> Any:
        """Load JSON file."""
        import json
        with open(path) as f:
            return json.load(f)

    @staticmethod
    def load_parquet(path: str) -> Any:
        """Load Parquet file."""
        import pandas as pd
        return pd.read_parquet(path)


if __name__ == "__main__":
    print("Data loaders available")
