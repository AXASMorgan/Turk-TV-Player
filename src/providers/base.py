"""Tüm kanal sağlayıcıları için soyut temel sınıf."""
from abc import ABC, abstractmethod
import requests
from src.core.models import StreamResult


class ChannelProvider(ABC):
    """Her resmî kanal için uygulanacak arayüz."""

    key: str = ""
    display_name: str = ""
    category: str = "Genel"

    @abstractmethod
    def get_stream_url(self) -> StreamResult:
        ...

    @staticmethod
    def _is_reachable(url: str) -> bool:
        """URL'nin erişilebilir olup olmadığını kontrol eder.

        HEAD yerine GET kullanır; bazı sunucular HEAD'i reddeder.
        User-Agent başlığı ekler; bazı CDN'ler aksi halde 403 döner.
        """
        try:
            resp = requests.get(
                url,
                timeout=10,
                stream=True,  # sadece başlıkları al, gövdeyi indirme
                allow_redirects=True,
                headers={
                    "User-Agent": (
                        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) "
                        "Chrome/120.0.0.0 Safari/537.36"
                    ),
                    "Accept": "*/*",
                },
            )
            # 2xx veya 3xx başarılı sayılır
            ok = resp.status_code < 400
            resp.close()
            return ok
        except requests.RequestException:
            return False
