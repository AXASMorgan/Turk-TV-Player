"""Now TV için provider."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class NowTVProvider(ChannelProvider):
    key = "nowtv"
    display_name = "Now TV"
    category = "Ulusal"
    logo_url = "https://commons.wikimedia.org/wiki/Special:FilePath/Now_TV_logo.svg?width=200"

    STREAM_URLS = [
        "https://uycyyuuzyh.turknet.ercdn.net/nphindgytw/nowtv/nowtv.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Now TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Now TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(success=False, error="Now TV yayın adreslerine ulaşılamadı")
