# Coding Conventions

## Module Organization

- src/config: Configuration management
- src/data: Data loading and validation
- src/models: Core model implementations
- src/features: Feature computation
- src/api: REST API endpoints
- src/monitoring: Metrics and logging

## Naming Conventions

- Classes: PascalCase
- Functions/variables: snake_case
- Constants: UPPER_SNAKE_CASE
- Private: _leading_underscore

## Type Hints

All functions must have type hints:

```python
def process_data(data: list[str]) -> dict[str, int]:
    """Process and count items."""
    return {}
```

## Docstrings

Use triple-quoted docstrings:

```python
def calculate(x: int, y: int) -> int:
    """
    Calculate sum of two numbers.
    
    Args:
        x: First number
        y: Second number
        
    Returns:
        int: Sum of x and y
    """
    return x + y
```

## Testing

- Test files in tests/ directory
- Named test_*.py
- Functions prefixed with test_
- Use pytest fixtures for setup

## Imports

Organize imports:
1. Standard library
2. Third-party
3. Local

Use isort for formatting.
