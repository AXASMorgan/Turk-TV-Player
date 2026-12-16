"""Otomatik oluşturulmuş provider: TGRT Haber."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TGRTHaberProvider(ChannelProvider):
    key = "tgrthaber"
    display_name = "TGRT Haber"
    category = "Haber"

    STREAM_URLS = [
        "https://tgrthaber-live.daioncdn.net/tgrthaber/tgrthaber_720p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TGRT Haber yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TGRT Haber için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TGRT Haber yayın adreslerine ulaşılamadı",
        )
