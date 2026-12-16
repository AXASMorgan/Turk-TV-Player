"""Otomatik oluşturulmuş provider: Kanal 7."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class Kanal7Provider(ChannelProvider):
    key = "kanal7"
    display_name = "Kanal 7"
    category = "Ulusal"

    STREAM_URLS = [
        "https://kanal7-live.daioncdn.net/kanal7/kanal7.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Kanal 7 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Kanal 7 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Kanal 7 yayın adreslerine ulaşılamadı",
        )
