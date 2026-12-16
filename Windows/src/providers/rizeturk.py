"""Otomatik oluşturulmuş provider: Rize Türk."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class RizeTurkProvider(ChannelProvider):
    key = "rizeturk"
    display_name = "Rize Türk"
    category = "Yerel"

    STREAM_URLS = [
        "https://yayin.rizeturk.com:3777/hybrid/play.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("Rize Türk yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("Rize Türk için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="Rize Türk yayın adreslerine ulaşılamadı",
        )
