"""What Network UPS Tools needs to start."""

import secrets

import pytest
from pytest_homeassistant_app import AppDefaults

# Not a fixed one, as the app refuses passwords that are known to be leaked
PASSWORD = secrets.token_hex(16)


@pytest.fixture
def app_defaults() -> AppDefaults:
    """It needs a user, and a UPS. This one is made up by a driver of NUT itself."""
    return {
        "options": {
            "users": [
                {
                    "username": "ada",
                    "password": PASSWORD,
                    "instcmds": ["all"],
                    "actions": [],
                }
            ],
            "devices": [
                {
                    "name": "myups",
                    "driver": "dummy-ups",
                    "port": "/data/myups.dev",
                    "config": [],
                }
            ],
            "shutdown_host": False,
        },
        "files": {"/data/myups.dev": "ups.status: OL\n"},
    }
