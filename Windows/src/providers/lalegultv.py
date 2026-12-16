"""Otomatik oluşturulmuş provider: Lalegül TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class LalegultvProvider(ChannelProvider):
    key = "lalegultv"
    display_name = "Lalegül TV"
    category = "Ulusal"

    STREAM_URLS = [
        "https://lbl.netmedya.net/hls/lalegultv.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Lalegül TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Lalegül TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Lalegül TV yayın adreslerine ulaşılamadı",
        )
