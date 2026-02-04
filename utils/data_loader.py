import json
from pathlib import Path
from typing import Any, Dict

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def _load(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def get_config() -> Dict[str, Any]:
    return _load(DATA_DIR / "config.json")

def get_credentials() -> Dict[str, Any]:
    return _load(DATA_DIR / "credentials.json")

def get_test_data() -> Dict[str, Any]:
    return _load(DATA_DIR / "test_data.json")
