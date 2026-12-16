"""Otomatik oluşturulmuş provider: TRT World."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRTWorldProvider(ChannelProvider):
    key = "trtworld"
    display_name = "TRT World"
    category = "Haber"

    STREAM_URLS = [
        "https://tv-trtworld.medya.trt.com.tr/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT World yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT World için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT World yayın adreslerine ulaşılamadı",
        )
