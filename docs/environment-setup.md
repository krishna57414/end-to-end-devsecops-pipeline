
# Development Environment

## Operating System

- Host: Windows 11
- Development environment: WSL2
- Linux distribution: Ubuntu 24.04.5 LTS
- Linux kernel: 6.6.87.2

## Development Tools

| Tool | Version |
|---|---|
| Git | 2.43.0 |
| Python | 3.12.3 |
| Pip | 26.3 |
| Docker Client | 29.7.2 |
| Docker Engine | 29.7.2 |
| GitHub CLI | 2.45.0 |

## Validation Completed

- WSL2 operational
- Python virtual environment created
- Docker WSL integration configured
- Docker client and server verified
- Docker hello-world container executed
- GitHub CLI authentication verified

## Engineering Decisions

- Use a Linux-first development workflow.
- Maintain isolated Python dependencies.
- Use Docker Desktop with WSL2 integration.
- Keep infrastructure local during initial development.
- Install additional infrastructure tools when required.
- Avoid storing credentials in source control.
