"""Otomatik oluşturulmuş provider: Halk TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class HalktvProvider(ChannelProvider):
    key = "halktv"
    display_name = "Halk TV"
    category = "Haber"

    STREAM_URLS = [
        "https://halktv.daioncdn.net/halktv/halktv_1080p.m3u8?app=c86957d3-74a7-44da-9ad2-dc358c769609",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Halk TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Halk TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Halk TV yayın adreslerine ulaşılamadı",
        )
