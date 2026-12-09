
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
