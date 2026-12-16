"""Otomatik oluşturulmuş provider: TRT Arabi."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TrtarabiProvider(ChannelProvider):
    key = "trtarabi"
    display_name = "TRT Arabi"
    category = "Ulusal"

    STREAM_URLS = [
        "https://tv-trtarabi.medya.trt.com.tr/master_720.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT Arabi yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT Arabi için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT Arabi yayın adreslerine ulaşılamadı",
        )
