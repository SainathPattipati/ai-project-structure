# AI Project Structure

Opinionated enterprise AI project structure with conventions, tooling, and best practices.

## Philosophy

Well-organized project structure is critical for AI/ML projects because:
- Team members can navigate code easily
- Standards enable reproducibility
- Clear separation of concerns
- Scalable development patterns

## Directory Structure

```
ai-project-structure/
├── src/                      # Source code
│   ├── config/              # Configuration management
│   ├── data/                # Data loading and validation
│   ├── models/              # ML model implementations
│   ├── features/            # Feature engineering
│   ├── api/                 # REST API endpoints
│   └── monitoring/          # Metrics and logging
├── tests/                   # Test suite
├── notebooks/               # Jupyter notebooks for exploration
├── docs/                    # Documentation
│   ├── CONVENTIONS.md       # Coding conventions
│   └── ADR_TEMPLATE.md      # Architecture decisions
├── scripts/                 # Utility scripts
├── Makefile                 # Common tasks
├── pyproject.toml           # Package configuration
├── .env.example             # Example environment variables
└── README.md                # This file
```

## Quick Start

```bash
# Install dependencies
make install

# Run tests
make test

# Format code
make format

# Train model
make train

# Start API
make serve
```

## Naming Conventions

### Modules
- Classes: PascalCase
- Functions: snake_case
- Constants: UPPER_SNAKE_CASE

### Files
- Python modules: snake_case.py
- Data files: descriptive_names
- Model checkpoints: model_name_v1.pkl

## Development Workflow

1. Create feature branch
2. Make changes with type hints
3. Write tests
4. Format code: `make format`
5. Run tests: `make test`
6. Create PR

## Configuration

Copy `.env.example` to `.env`:
```bash
cp .env.example .env
# Edit with your settings
```

## Tools

- **Code Formatting**: Black, isort
- **Linting**: Ruff, mypy
- **Testing**: Pytest
- **Task Running**: Make
- **Pre-commit**: Automated checks

## Best Practices

- Type hints on all functions
- Docstrings for modules and classes
- Unit tests for all components
- Data validation at boundaries
- Configuration via environment
- Logging not print statements

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md)

## License

MIT
