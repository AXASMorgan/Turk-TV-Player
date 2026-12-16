"""Otomatik oluşturulmuş provider: TRT Türk."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRTTurkProvider(ChannelProvider):
    key = "trtturk"
    display_name = "TRT Türk"
    category = "Ulusal"

    STREAM_URLS = [
        "https://tv-trtturk.medya.trt.com.tr/master_720.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT Türk yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT Türk için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT Türk yayın adreslerine ulaşılamadı",
        )
