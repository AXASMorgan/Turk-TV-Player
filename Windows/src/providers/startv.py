"""Star TV için provider."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class StarTVProvider(ChannelProvider):
    key = "startv"
    display_name = "Star TV"
    category = "Ulusal"
    logo_url = "https://commons.wikimedia.org/wiki/Special:FilePath/Star_TV_logo.svg?width=200"

    STREAM_URLS = [
        "https://dogus.daioncdn.net/startv/startv.m3u8?app=startv_web",
        "https://dogus.daioncdn.net/startv/startv_720p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Star TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Star TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(success=False, error="Star TV yayın adreslerine ulaşılamadı")
