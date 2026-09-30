# Cloud-Native AI Ops

Reference architecture for **deploying and operating AI services** with containers, CI/CD, health probes, configuration, and promotion patterns across Azure, AWS, and GCP-shaped environments.

## Architecture Focus

- Containerized AI API service
- GitHub Actions CI (lint/test/image build pattern)
- Kubernetes deployment manifests
- Environment configuration and secrets discipline
- Health, readiness, and rollback-friendly releases

## High-Level Architecture

```mermaid
flowchart LR
  GitHub --> Actions
  Actions --> Registry[(Container Registry)]
  Registry --> K8s[Kubernetes]
  K8s --> AIService
  AIService --> Models[Model Endpoint]
  AIService --> Observability
```

## Key Capabilities

| Area | Contents |
|---|---|
| Service | FastAPI AI gateway stub |
| Docker | Multi-stage Dockerfile |
| K8s | Deployment + Service + probes |
| CI | GitHub Actions workflow template |
| Terraform | Optional skeleton for cloud resources |

## Technology Stack

- Python 3.11+
- FastAPI
- Docker
- Kubernetes manifests
- GitHub Actions
- Terraform skeleton (optional)

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
docker build -t cloud-native-ai-ops:local .
```

## Example Usage

```bash
uvicorn src.app:app --port 8080
curl localhost:8080/health
```

## Security Considerations

- Inject secrets via runtime secret stores
- Non-root container user
- Pin base image digests in production
- Separate build and deploy identities

## Known Limitations

- Cloud provider modules are skeletons
- No real model hosting included

## License

MIT
