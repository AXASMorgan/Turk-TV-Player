"""Otomatik oluşturulmuş provider: Teve2."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class Teve2Provider(ChannelProvider):
    key = "teve2"
    display_name = "Teve2"
    category = "Ulusal"

    STREAM_URLS = [
        "https://live.duhnet.tv/S2/HLS_LIVE/teve2np/track_4_1000/playlist.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Teve2 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Teve2 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Teve2 yayın adreslerine ulaşılamadı",
        )
