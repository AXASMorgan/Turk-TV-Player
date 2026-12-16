"""Otomatik oluşturulmuş provider: TRT Kurdî."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRTKurdiProvider(ChannelProvider):
    key = "trtkurdi"
    display_name = "TRT Kurdî"
    category = "Ulusal"

    STREAM_URLS = [
        "https://tv-trtkurdi.medya.trt.com.tr/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT Kurdî yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT Kurdî için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT Kurdî yayın adreslerine ulaşılamadı",
        )
