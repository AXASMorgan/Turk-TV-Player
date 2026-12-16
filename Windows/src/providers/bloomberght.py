"""Otomatik oluşturulmuş provider: Bloomberg HT."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class BloomberghtProvider(ChannelProvider):
    key = "bloomberght"
    display_name = "Bloomberg HT"
    category = "Haber"

    STREAM_URLS = [
        "https://tv.ensonhaber.com/tv/tr/bloomberght/index.m3u8",
        "https://ensonhaber-live.ercdn.net/bloomberght/bloomberght_720p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Bloomberg HT yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Bloomberg HT için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Bloomberg HT yayın adreslerine ulaşılamadı",
        )
