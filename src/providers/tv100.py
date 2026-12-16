"""Otomatik oluşturulmuş provider: TV100."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TV100Provider(ChannelProvider):
    key = "tv100"
    display_name = "TV100"
    category = "Haber"

    STREAM_URLS = [
        "https://tv100-live.daioncdn.net/tv100/tv100_1080p.m3u8",
        "https://fta.ektv.in/live/310/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TV100 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TV100 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TV100 yayın adreslerine ulaşılamadı",
        )
