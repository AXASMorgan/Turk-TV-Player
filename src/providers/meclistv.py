"""Otomatik oluşturulmuş provider: Meclis TV."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class MeclistvProvider(ChannelProvider):
    key = "meclistv"
    display_name = "Meclis TV"
    category = "Ulusal"

    STREAM_URLS = [
        "https://meclistv-live.ercdn.net/meclistv/meclistv_720p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Meclis TV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Meclis TV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Meclis TV yayın adreslerine ulaşılamadı",
        )
