"""Otomatik oluşturulmuş provider: Sözcü TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class SozcutvProvider(ChannelProvider):
    key = "sozcutv"
    display_name = "Sözcü TV"
    category = "Haber"

    STREAM_URLS = [
        "https://helga.iptv2022.com/szc_tv/index.m3u8",
        "https://szctvdvr.blutv.com/blutv_szctv_dvr/live_720p4350000kbps/index.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Sözcü TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Sözcü TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Sözcü TV yayın adreslerine ulaşılamadı",
        )
