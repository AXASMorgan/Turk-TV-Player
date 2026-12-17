"""Otomatik oluşturulmuş provider: 24 TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class Tv24Provider(ChannelProvider):
    key = "tv24"
    display_name = "24 TV"
    category = "Haber"

    STREAM_URLS = [
        "https://kanal24-live.lg.mncdn.com/kanal24_turkmedya/live_480p1250000kbps/index.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("24 TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("24 TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="24 TV yayın adreslerine ulaşılamadı",
        )
