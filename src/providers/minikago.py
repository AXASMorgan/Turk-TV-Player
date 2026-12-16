"""Otomatik oluşturulmuş provider: Minika Go."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class MinikagoProvider(ChannelProvider):
    key = "minikago"
    display_name = "Minika Go"
    category = "Çocuk"

    STREAM_URLS = [
        "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/minikago/minikago.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Minika Go yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Minika Go için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Minika Go yayın adreslerine ulaşılamadı",
        )
