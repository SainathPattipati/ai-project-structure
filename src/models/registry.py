"""Model registry for versioning and discovery."""
from typing import Optional


class ModelRegistry:
    """Registry for model management."""

    def __init__(self):
        """Initialize registry."""
        self.models: dict = {}

    def register(self, name: str, model: any, version: str) -> None:
        """Register model."""
        key = f"{name}:{version}"
        self.models[key] = model

    def get(self, name: str, version: Optional[str] = None) -> any:
        """Get model by name and version."""
        if version:
            return self.models.get(f"{name}:{version}")
        return self.models.get(name)

    def list_models(self) -> list:
        """List all registered models."""
        return list(self.models.keys())
