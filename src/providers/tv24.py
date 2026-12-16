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
        "https://tv.ensonhaber.com/tv24/tv24.m3u8",
        "https://streams.uzunmuhalefet.com/stream/35b6fa6f-7915-4303-8198-30c2d7b82929.m3u8",
        "https://turkmedya-live.ercdn.net/tv24/tv24_720p.m3u8",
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
