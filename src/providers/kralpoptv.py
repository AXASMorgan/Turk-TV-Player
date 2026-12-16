"""Otomatik oluşturulmuş provider: Kral Pop TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class KralpoptvProvider(ChannelProvider):
    key = "kralpoptv"
    display_name = "Kral Pop TV"
    category = "Müzik"

    STREAM_URLS = [
        "https://dogus-live.daioncdn.net/kralpoptv/playlist.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Kral Pop TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Kral Pop TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Kral Pop TV yayın adreslerine ulaşılamadı",
        )
