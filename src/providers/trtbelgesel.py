"""Otomatik oluşturulmuş provider: TRT Belgesel."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRTBelgeselProvider(ChannelProvider):
    key = "trtbelgesel"
    display_name = "TRT Belgesel"
    category = "Belgesel"

    STREAM_URLS = [
        "https://tv-trtbelgesel-dai.medya.trt.com.tr/master.m3u8",
        "https://tv-trtbelgesel.live.trt.com.tr/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT Belgesel yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TRT Belgesel için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT Belgesel yayın adreslerine ulaşılamadı",
        )
