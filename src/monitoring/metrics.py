"""Standard metrics setup."""


class MetricsCollector:
    """Collect application metrics."""

    def __init__(self):
        """Initialize metrics."""
        self.metrics = {}

    def record_metric(self, name: str, value: float) -> None:
        """Record metric."""
        self.metrics[name] = value

    def get_metrics(self) -> dict:
        """Get all metrics."""
        return self.metrics
