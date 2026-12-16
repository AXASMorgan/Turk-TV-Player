"""Otomatik oluşturulmuş provider: Dost TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class DosttvProvider(ChannelProvider):
    key = "dosttv"
    display_name = "Dost TV"
    category = "Ulusal"

    STREAM_URLS = [
        "https://dost.stream.emsal.im/tv/live.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Dost TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Dost TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Dost TV yayın adreslerine ulaşılamadı",
        )
