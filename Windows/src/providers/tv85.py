"""Otomatik oluşturulmuş provider: TV8.5."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class Tv85Provider(ChannelProvider):
    key = "tv85"
    display_name = "TV8.5"
    category = "Ulusal"

    STREAM_URLS = [
        "https://rkhubpaomb.turknet.ercdn.net/fwjkgpasof/tv8bucuk/tv8bucuk.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TV8.5 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("TV8.5 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TV8.5 yayın adreslerine ulaşılamadı",
        )
