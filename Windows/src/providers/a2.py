"""Otomatik oluşturulmuş provider: A2."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class A2Provider(ChannelProvider):
    key = "a2"
    display_name = "A2"
    category = "Ulusal"

    STREAM_URLS = [
        "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/a2tv/a2tv_1080p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("A2 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("A2 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="A2 yayın adreslerine ulaşılamadı",
        )
