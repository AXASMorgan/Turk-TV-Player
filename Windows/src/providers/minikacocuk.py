"""Otomatik oluşturulmuş provider: Minika Çocuk."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class MinikacocukProvider(ChannelProvider):
    key = "minikacocuk"
    display_name = "Minika Çocuk"
    category = "Çocuk"

    STREAM_URLS = [
        "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/minikago_cocuk/minikago_cocuk.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Minika Çocuk yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Minika Çocuk için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Minika Çocuk yayın adreslerine ulaşılamadı",
        )
