"""Yerel logo dosyalarını yönetir."""
from pathlib import Path
from typing import Optional, Tuple
from src.core.paths import resource_path
from src.utils.logger import get_logger

logger = get_logger(__name__)

LOCAL_EXTENSIONS = (".svg", ".png", ".jpg", ".jpeg", ".webp")


class LogoManager:
    """Kanal key'ine göre yerel logo dosyası döndürür."""

    def __init__(self) -> None:
        self.local_dir = resource_path("assets/logos")

    def get_source(self, key: str) -> Optional[Tuple[str, str]]:
        if not key:
            return None
        for ext in LOCAL_EXTENSIONS:
            candidate = self.local_dir / f"{key}{ext}"
            if candidate.is_file():
                return ("local", str(candidate))
        return None

    def reload(self) -> None:
        pass  # yerel dosyalar zaten her çağrıda taranıyor
