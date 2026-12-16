"""ATV için provider."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ATVProvider(ChannelProvider):
    key = "atv"
    display_name = "ATV"
    category = "Ulusal"
    logo_url = "https://commons.wikimedia.org/wiki/Special:FilePath/ATV_logo.svg?width=200"

    STREAM_URLS = [
        "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/atv/atv_1080p.m3u8",
        "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/atv/atv_720p.m3u8",
        "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/atv/atv_360p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("ATV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("ATV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(success=False, error="ATV yayın adreslerine ulaşılamadı")
