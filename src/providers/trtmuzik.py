"""Otomatik oluşturulmuş provider: TRT Müzik."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRTMuzikProvider(ChannelProvider):
    key = "trtmuzik"
    display_name = "TRT Müzik"
    category = "Müzik"

    STREAM_URLS = [
        "https://tv-trtmuzik.medya.trt.com.tr/master_720.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT Müzik yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT Müzik için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT Müzik yayın adreslerine ulaşılamadı",
        )
