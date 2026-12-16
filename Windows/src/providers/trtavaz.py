"""Otomatik oluşturulmuş provider: TRT Avaz."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRTAvazProvider(ChannelProvider):
    key = "trtavaz"
    display_name = "TRT Avaz"
    category = "Ulusal"

    STREAM_URLS = [
        "https://tv-trtavaz.medya.trt.com.tr/master_720.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT Avaz yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT Avaz için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT Avaz yayın adreslerine ulaşılamadı",
        )
