# Deployment Guide

## Docker Setup

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml .
RUN pip install -e .
COPY . .
CMD ["python", "-m", "src.api.app"]
```

## Environment Setup

Set required environment variables in `.env`:
- APP_ENV=production
- LOG_LEVEL=INFO
- API_WORKERS=4

## Kubernetes

Deploy with:
```bash
kubectl apply -f k8s/deployment.yaml
```

## Monitoring

Enable monitoring in src/monitoring/metrics.py
