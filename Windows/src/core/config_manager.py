"""Kullanıcı ayarlarının kalıcı yönetimi."""
import json
from pathlib import Path
from typing import Any
from src.core.paths import user_data_dir

CONFIG_PATH = user_data_dir() / "settings.json"

DEFAULT_CONFIG: dict[str, Any] = {
    "favorites": [],
    "last_watched": [],
    "volume": 80,
    "theme": "dark",
    "window": {"width": 1280, "height": 720},
}


class ConfigManager:
    def __init__(self) -> None:
        self._data = self._load()

    def _load(self) -> dict[str, Any]:
        if CONFIG_PATH.exists():
            try:
                with CONFIG_PATH.open("r", encoding="utf-8") as f:
                    data = json.load(f)
                return {**DEFAULT_CONFIG, **data}
            except (json.JSONDecodeError, OSError):
                pass
        return dict(DEFAULT_CONFIG)

    def save(self) -> None:
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with CONFIG_PATH.open("w", encoding="utf-8") as f:
            json.dump(self._data, f, ensure_ascii=False, indent=2)

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value
        self.save()
