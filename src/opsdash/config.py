from __future__ import annotations

from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_TARGETS_PATH = PROJECT_ROOT / 'config' / 'targets.yaml'


def load_targets(path: Path | None = None) -> dict:
    targets_path = Path(path) if path else DEFAULT_TARGETS_PATH
    if not targets_path.exists():
        return {}
    with targets_path.open('r', encoding='utf-8') as handle:
        data = yaml.safe_load(handle) or {}
    return data
