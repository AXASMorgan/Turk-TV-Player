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
        """URL'nin erişilebilir olup olmadığını kontrol eder."""
        try:
            resp = requests.head(
                url,
                timeout=5,
                allow_redirects=True,
                headers={"User-Agent": "Mozilla/5.0"},
            )
            return resp.status_code < 400
        except requests.RequestException:
            return False
