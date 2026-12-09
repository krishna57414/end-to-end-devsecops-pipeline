
# End-to-End DevSecOps Pipeline

## Overview

A production-style DevSecOps project demonstrating
secure and automated software delivery using
GitHub Actions, Docker, Kubernetes, Terraform,
and automated security validation.

## Problem Statement

Traditional software delivery pipelines can introduce
security vulnerabilities, exposed credentials,
infrastructure misconfigurations, and inconsistent
deployments.

This project aims to integrate security throughout
the software development lifecycle.

## Project Objectives

- Automate application testing and delivery.
- Detect sensitive credentials in source code.
- Identify application and container vulnerabilities.
- Validate infrastructure configurations.
- Generate a Software Bill of Materials (SBOM).
- Sign and verify container images.
- Deploy applications to a Kubernetes environment.
- Prevent insecure releases through security gates.

## Planned Technology Stack

| Category | Technology |
|---|---|
| Application | Python, FastAPI |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Containers | Docker |
| Orchestration | Kubernetes |
| Infrastructure | Terraform |
| Secret Detection | Gitleaks |
| Static Analysis | Bandit |
| Vulnerability Scanning | Trivy |
| IaC Security | Checkov |
| SBOM | Syft |
| Image Signing | Cosign |
| Cloud | AWS (optional deployment) |

## Project Status

Under active development.

## Development Approach

The project follows a ticket-based engineering
workflow with incremental implementation,
automated testing, security validation,
and technical documentation.

## Environment

- Ubuntu 24.04 LTS on WSL2
- Python 3.12
- Docker
- Git
- Visual Studio Code

## Disclaimer

This is an independent engineering portfolio
project using a simulated enterprise scenario.


## Local Application Setup

### Prerequisites

- Python 3.12
- Git

### Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Run the Application

```bash
python -m uvicorn app.main:app \
  --host 127.0.0.1 --port 8000 --reload
```

### API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| / | GET | Service information |
| /health | GET | Application liveness |
| /ready | GET | Basic application readiness |
| /version | GET | Application version |
| /docs | GET | Interactive API documentation |
| /openapi.json | GET | OpenAPI specification |

### Environment Configuration

| Variable | Default |
|---|---|
| APP_NAME | DevSecOps Demo API |
| APP_VERSION | 0.1.0 |
| APP_ENV | development |

### Implementation Progress

- [x] Development environment setup
- [x] GitHub repository initialization
- [x] FastAPI microservice implementation
- [x] Manual API endpoint validation
- [ ] Automated application testing
- [ ] Docker containerization
- [ ] CI/CD pipeline
- [ ] Automated security scanning
- [ ] Infrastructure as Code
- [ ] Software supply chain security
- [ ] Kubernetes deployment
