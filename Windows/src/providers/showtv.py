"""Show TV için provider."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ShowTVProvider(ChannelProvider):
    key = "showtv"
    display_name = "Show TV"
    category = "Ulusal"
    logo_url = "https://commons.wikimedia.org/wiki/Special:FilePath/Show_TV_logo.svg?width=200"

    STREAM_URLS = [
        "https://rmtftbjlne.turknet.ercdn.net/bpeytmnqyp/showtv/showtv_720p.m3u8",
        "https://ciner-live.daioncdn.net/showtv/showtv_720p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Show TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Show TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(success=False, error="Show TV yayın adreslerine ulaşılamadı")
