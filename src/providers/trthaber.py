"""TRT Haber için provider."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRTHaberProvider(ChannelProvider):
    key = "trthaber"
    display_name = "TRT Haber"
    category = "Haber"
    logo_url = "https://commons.wikimedia.org/wiki/Special:FilePath/TRT_Haber_logo.svg?width=200"

    STREAM_URLS = [
        "https://tv-trthaber.medya.trt.com.tr/master_720.m3u8",
        "https://tv-trthaber.live.trt.com.tr/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT Haber yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT Haber için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(success=False, error="TRT Haber yayın adreslerine ulaşılamadı")
