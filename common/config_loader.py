import os
from functools import lru_cache
from pathlib import Path
from typing import Any

from common.yaml_loader import read_yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def project_path(*parts: str) -> Path:
    return PROJECT_ROOT.joinpath(*parts)


@lru_cache(maxsize=1)
def load_config() -> dict[str, Any]:
    return read_yaml(project_path("config", "config.yaml"))


@lru_cache(maxsize=1)
def load_db_config() -> dict[str, Any]:
    return read_yaml(project_path("config", "db.yaml"))


def current_env() -> str:
    config = load_config()
    return os.getenv("TEST_ENV", config.get("env", "test"))


def get_env_config(env: str | None = None) -> dict[str, Any]:
    config = load_config()
    selected_env = env or current_env()
    if selected_env not in config:
        available = ", ".join(k for k, v in config.items() if isinstance(v, dict))
        raise KeyError(f"Environment '{selected_env}' is not configured. Available: {available}")

    env_config = dict(config[selected_env])
    env_config["env"] = selected_env
    return env_config


def get_config_value(key: str, default: Any = None, env: str | None = None) -> Any:
    return get_env_config(env).get(key, default)
