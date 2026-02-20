"""Abstract base model with standard interface."""
from abc import ABC, abstractmethod
from typing import Any


class BaseModel(ABC):
    """Abstract base model."""

    def __init__(self, name: str = "BaseModel"):
        """Initialize model."""
        self.name = name
        self.is_trained = False

    @abstractmethod
    def train(self, data: Any) -> None:
        """Train model."""
        pass

    @abstractmethod
    def predict(self, data: Any) -> Any:
        """Make predictions."""
        pass

    @abstractmethod
    def evaluate(self, data: Any) -> dict:
        """Evaluate model."""
        pass

    def save(self, path: str) -> None:
        """Save model to disk."""
        pass

    def load(self, path: str) -> None:
        """Load model from disk."""
        pass
