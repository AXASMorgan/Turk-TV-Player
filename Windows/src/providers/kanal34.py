"""Otomatik oluşturulmuş provider: Kanal 34."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class Kanal34Provider(ChannelProvider):
    key = "kanal34"
    display_name = "Kanal 34"
    category = "Yerel"

    STREAM_URLS = [
        "https://live.euromediacenter.com/kanal34/tracks-v1a1/mono.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Kanal 34 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Kanal 34 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Kanal 34 yayın adreslerine ulaşılamadı",
        )
