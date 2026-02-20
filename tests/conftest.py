"""Pytest configuration and fixtures."""
import pytest


@pytest.fixture
def sample_data():
    """Sample test data."""
    return {"test": "data"}


@pytest.fixture
def test_config():
    """Test configuration."""
    return {"debug": True}
