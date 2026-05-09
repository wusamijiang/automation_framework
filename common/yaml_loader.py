from pathlib import Path
from typing import Any

import yaml


def _resolve_path(file_path: str | Path) -> Path:
    path = Path(file_path)
    if path.is_absolute():
        return path
    return Path(__file__).resolve().parents[1].joinpath(path)


def read_yaml(file_path: str | Path) -> dict[str, Any]:
    path = _resolve_path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"YAML file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file) or {}

    if not isinstance(data, dict):
        raise ValueError(f"YAML root must be a mapping: {path}")
    return data


def get_yaml_section(file_path: str | Path, section: str) -> Any:
    data = read_yaml(file_path)
    if section not in data:
        raise KeyError(f"Section '{section}' not found in YAML file: {file_path}")
    return data[section]
