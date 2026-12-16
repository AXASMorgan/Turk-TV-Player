"""Otomatik oluşturulmuş provider: HT Spor."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class HTSporProvider(ChannelProvider):
    key = "htspor"
    display_name = "HT Spor"
    category = "Spor"

    STREAM_URLS = [
        "https://ciner.daioncdn.net/ht-spor/ht-spor.m3u8?app=web",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("HT Spor yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("HT Spor için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="HT Spor yayın adreslerine ulaşılamadı",
        )
