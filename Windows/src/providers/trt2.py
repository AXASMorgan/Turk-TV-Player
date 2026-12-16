"""Otomatik oluşturulmuş provider: TRT 2."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRT2Provider(ChannelProvider):
    key = "trt2"
    display_name = "TRT 2"
    category = "Ulusal"

    STREAM_URLS = [
        "https://tv-trt2.medya.trt.com.tr/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT 2 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT 2 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT 2 yayın adreslerine ulaşılamadı",
        )
