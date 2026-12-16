"""Otomatik oluşturulmuş provider: Beyaz TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class BeyazTVProvider(ChannelProvider):
    key = "beyaztv"
    display_name = "Beyaz TV"
    category = "Ulusal"

    STREAM_URLS = [
        "https://beyaztv-live.daioncdn.net/beyaztv/beyaztv_1080p.m3u8",
        "https://beyaztv-live.daioncdn.net/beyaztv/beyaztv_720p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Beyaz TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Beyaz TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Beyaz TV yayın adreslerine ulaşılamadı",
        )
