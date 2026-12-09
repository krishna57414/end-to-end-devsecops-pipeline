
import json
import subprocess
import sys


def load_settings():
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "import json; "
                "from dataclasses import asdict; "
                "from app.config import settings; "
                "print(json.dumps(asdict(settings)))"
            ),
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    return json.loads(result.stdout)


def test_default_configuration(monkeypatch):
    monkeypatch.delenv("APP_NAME", raising=False)
    monkeypatch.delenv("APP_VERSION", raising=False)
    monkeypatch.delenv("APP_ENV", raising=False)

    settings = load_settings()

    assert settings["app_name"] == "DevSecOps Demo API"
    assert settings["app_version"] == "0.1.0"
    assert settings["environment"] == "development"


def test_environment_configuration(monkeypatch):
    monkeypatch.setenv("APP_NAME", "Staging API")
    monkeypatch.setenv("APP_VERSION", "2.0.0")
    monkeypatch.setenv("APP_ENV", "staging")

    settings = load_settings()

    assert settings["app_name"] == "Staging API"
    assert settings["app_version"] == "2.0.0"
    assert settings["environment"] == "staging"
