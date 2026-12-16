"""TRT Spor için provider."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRTSporProvider(ChannelProvider):
    key = "trtspor"
    display_name = "TRT Spor"
    category = "Spor"
    logo_url = "https://commons.wikimedia.org/wiki/Special:FilePath/TRT_Spor_logo.svg?width=200"

    STREAM_URLS = [
        "https://tv-trtspor1.medya.trt.com.tr/master.m3u8",
        "https://tv-trtspor1.live.trt.com.tr/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT Spor yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT Spor için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(success=False, error="TRT Spor yayın adreslerine ulaşılamadı")
