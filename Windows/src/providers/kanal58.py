"""Otomatik oluşturulmuş provider: Kanal 58."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class Kanal58Provider(ChannelProvider):
    key = "kanal58"
    display_name = "Kanal 58"
    category = "Yerel"

    STREAM_URLS = [
        "https://live.artidijitalmedya.com/artidijital_kanal58/kanal58/chunks.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Kanal 58 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Kanal 58 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Kanal 58 yayın adreslerine ulaşılamadı",
        )
