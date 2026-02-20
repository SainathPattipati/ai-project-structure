"""Feature computation and caching."""
from typing import Any


class FeatureStore:
    """Compute and store features."""

    def __init__(self):
        """Initialize feature store."""
        self.features: dict[str, Any] = {}

    def compute_feature(self, name: str, data: Any) -> Any:
        """Compute feature."""
        return None

    def get_feature(self, name: str) -> Any:
        """Get cached feature."""
        return self.features.get(name)

    def cache_feature(self, name: str, value: Any) -> None:
        """Cache feature."""
        self.features[name] = value
