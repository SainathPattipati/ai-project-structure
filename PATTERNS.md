# Common Patterns

## Configuration Pattern

```python
from src.config.settings import settings

# Access settings anywhere
db_url = settings.db_url
```

## Data Loading Pattern

```python
from src.data.loaders import DataLoader

data = DataLoader.load_csv("data.csv")
```

## Model Pattern

```python
from src.models.base_model import BaseModel

class MyModel(BaseModel):
    def train(self, data):
        pass
```

## Feature Engineering

```python
from src.features.feature_store import FeatureStore

store = FeatureStore()
store.cache_feature("important_feature", value)
```
