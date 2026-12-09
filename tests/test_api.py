
from app.config import settings


def test_root_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the DevSecOps Demo API",
        "service": settings.app_name,
        "environment": settings.environment,
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_readiness_endpoint(client):
    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_version_endpoint(client):
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {
        "version": settings.app_version
    }


def test_invalid_endpoint(client):
    response = client.get("/invalid")

    assert response.status_code == 404
    assert response.json() == {"detail": "Not Found"}


def test_unsupported_http_method(client):
    response = client.post("/health")

    assert response.status_code == 405


def test_response_content_type(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"


def test_swagger_documentation(client):
    response = client.get("/docs")

    assert response.status_code == 200


def test_openapi_schema(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200

    schema = response.json()

    expected_paths = {
        "/",
        "/health",
        "/ready",
        "/version",
    }

    assert expected_paths.issubset(schema["paths"])
