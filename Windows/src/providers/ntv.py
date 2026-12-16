"""Otomatik oluşturulmuş provider: NTV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class NTVProvider(ChannelProvider):
    key = "ntv"
    display_name = "NTV"
    category = "Haber"

    STREAM_URLS = [
        "https://dogus.daioncdn.net/ntv/ntv_720p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("NTV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("NTV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="NTV yayın adreslerine ulaşılamadı",
        )
