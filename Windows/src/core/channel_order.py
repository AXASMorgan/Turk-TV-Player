"""Kanal sıralaması yönetimi - config/channels.json üzerinden."""
import json
from pathlib import Path
from typing import Iterable
from src.core.models import Channel
from src.core.paths import user_data_dir
from src.utils.logger import get_logger

logger = get_logger(__name__)

ORDER_PATH = user_data_dir() / "channels.json"


class ChannelOrderManager:
    """Kanal sıralamasını config dosyasından okur ve uygular."""

    def __init__(self, path: Path = ORDER_PATH) -> None:
        self.path = path
        self._order: list[str] = []
        self._load()

    def _load(self) -> None:
        if not self.path.exists():
            return
        try:
            with self.path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            self._order = list(data.get("order", []))
            logger.info(
                "Kanal sıralaması yüklendi (%d giriş)", len(self._order)
            )
        except (json.JSONDecodeError, OSError) as e:
            logger.warning("Sıralama dosyası okunamadı: %s", e)

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(
                {"order": self._order}, f, ensure_ascii=False, indent=2
            )

    def ensure_initialized(self, all_keys: Iterable[str]) -> None:
        """Dosya yoksa mevcut tüm kanallarla oluşturur."""
        if self.path.exists():
            return
        self._order = list(all_keys)
        self.save()
        logger.info("Sıralama dosyası oluşturuldu: %s", self.path)

    def sort(self, channels: list[Channel]) -> list[Channel]:
        """
        Kanalları config sırasına göre sıralar.
        - Config'de olanlar: listedeki sırayla
        - Config'de olmayanlar: sona, alfabetik
        """
        index = {key: i for i, key in enumerate(self._order)}

        def sort_key(ch: Channel):
            if ch.provider_key in index:
                return (0, index[ch.provider_key], ch.name.lower())
            return (1, 0, ch.name.lower())

        return sorted(channels, key=sort_key)

    def reload(self) -> None:
        """Dosyayı yeniden okur (dosya düzenlendikten sonra çağrılabilir)."""
        self._order = []
        self._load()
