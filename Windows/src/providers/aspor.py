"""Otomatik oluşturulmuş provider: A Spor."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ASporProvider(ChannelProvider):
    key = "aspor"
    display_name = "A Spor"
    category = "Spor"

    STREAM_URLS = [
        "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/aspor/aspor.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("A Spor yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("A Spor için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="A Spor yayın adreslerine ulaşılamadı",
        )
