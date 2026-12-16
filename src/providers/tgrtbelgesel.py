"""Otomatik oluşturulmuş provider: TGRT Belgesel."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TgrtbelgeselProvider(ChannelProvider):
    key = "tgrtbelgesel"
    display_name = "TGRT Belgesel"
    category = "Belgesel"

    STREAM_URLS = [
        "https://b01c02nl.mediatriple.net/videoonlylive/mtsxxkzwwuqtglive/broadcast_5fe462afc6a0e.smil/playlist.m3u8",
        "http://stream.tvcdn.net/belgesel/tgrt-belgesel.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TGRT Belgesel yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TGRT Belgesel için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TGRT Belgesel yayın adreslerine ulaşılamadı",
        )
