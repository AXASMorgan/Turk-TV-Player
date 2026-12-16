"""Otomatik oluşturulmuş provider: İlke TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class IlketvProvider(ChannelProvider):
    key = "ilketv"
    display_name = "İlke TV"
    category = "Ulusal"

    STREAM_URLS = [
        "https://stream.ilketv.com.tr/hls/ilkecanli.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("İlke TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("İlke TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="İlke TV yayın adreslerine ulaşılamadı",
        )
