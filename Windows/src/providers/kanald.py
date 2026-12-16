"""Kanal D için provider."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class KanalDProvider(ChannelProvider):
    key = "kanald"
    display_name = "Kanal D"
    category = "Ulusal"
    logo_url = "https://commons.wikimedia.org/wiki/Special:FilePath/Kanal_D_logo.svg?width=200"

    STREAM_URLS = [
        "https://demiroren.daioncdn.net/kanald/kanald.m3u8?app=kanald_web&ce=3",
        "http://ackaxsqacw.turknet.ercdn.net/ozfkfbbjba/kanald/kanald.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Kanal D yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Kanal D için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(success=False, error="Kanal D yayın adreslerine ulaşılamadı")
