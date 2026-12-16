"""Otomatik oluşturulmuş provider: FB TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class FBTVProvider(ChannelProvider):
    key = "fbtv"
    display_name = "FB TV"
    category = "Spor"

    STREAM_URLS = [
        "http://1hskrdto.rocketcdn.com/fenerbahcetv.smil/playlist.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("FB TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("FB TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="FB TV yayın adreslerine ulaşılamadı",
        )
