"""Otomatik oluşturulmuş provider: Kanal 7 Avrupa."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class Kanal7avrupaProvider(ChannelProvider):
    key = "kanal7avrupa"
    display_name = "Kanal 7 Avrupa"
    category = "Ulusal"

    STREAM_URLS = [
        "https://livetv.radyotvonline.net/kanal7live/kanal7avr/playlist.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Kanal 7 Avrupa yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Kanal 7 Avrupa için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Kanal 7 Avrupa yayın adreslerine ulaşılamadı",
        )
