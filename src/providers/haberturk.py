"""Otomatik oluşturulmuş provider: Habertürk."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class HaberturkProvider(ChannelProvider):
    key = "haberturk"
    display_name = "Habertürk"
    category = "Haber"

    STREAM_URLS = [
        "http://live-ciner.mncdn.net/haberturk/haberturk1/playlist.m3u8",
        "https://rmtftbjlne.turknet.ercdn.net/bpeytmnqyp/haberturktv/haberturktv_1080p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Habertürk yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Habertürk için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Habertürk yayın adreslerine ulaşılamadı",
        )
