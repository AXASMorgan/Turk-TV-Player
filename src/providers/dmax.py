"""Otomatik oluşturulmuş provider: DMax."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class DmaxProvider(ChannelProvider):
    key = "dmax"
    display_name = "DMax"
    category = "Belgesel"

    STREAM_URLS = [
        "http://dygvideo.dygdigital.com/live/hls/dmaxdai?m3u8",
        "http://c3921155.edmonst.net/iptv/DVHP2VB5QXL7UC/2290/index.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("DMax yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("DMax için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="DMax yayın adreslerine ulaşılamadı",
        )
