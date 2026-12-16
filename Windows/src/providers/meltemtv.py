"""Otomatik oluşturulmuş provider: Meltem TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class MeltemtvProvider(ChannelProvider):
    key = "meltemtv"
    display_name = "Meltem TV"
    category = "Ulusal"

    STREAM_URLS = [
        "https://vhxyrsly.rocketcdn.com/meltemtv/playlist.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Meltem TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Meltem TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Meltem TV yayın adreslerine ulaşılamadı",
        )
