"""Otomatik oluşturulmuş provider: TRT EBA Ortaokul."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TrtebaortaokulProvider(ChannelProvider):
    key = "trtebaortaokul"
    display_name = "TRT EBA Ortaokul"
    category = "Eğitim"

    STREAM_URLS = [
        "https://tv-e-okul01.medya.trt.com.tr/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT EBA Ortaokul yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT EBA Ortaokul için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT EBA Ortaokul yayın adreslerine ulaşılamadı",
        )
