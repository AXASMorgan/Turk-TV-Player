"""ATV için provider - Referer başlığı ile token gerektiren akış."""
import requests
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)

ATV_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Referer": "https://www.atv.com.tr/",
    "Origin": "https://www.atv.com.tr",
}


class ATVProvider(ChannelProvider):
    key = "atv"
    display_name = "ATV"
    category = "Ulusal"

    STREAM_URLS = [
        # Turkuvaz ERCDN - Referer başlığı ile çalışır
        "https://trkvz-live.ercdn.net/atvhd/atvhd.m3u8",
        "http://trkvz-live.ercdn.net/atvhd/atvhd.m3u8",
        # TurkNet ERCDN - bazı bağlantılarda çalışır
        "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/atv/atv_360p.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        for url in self.STREAM_URLS:
            if self._check_with_headers(url):
                logger.info("ATV yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)
        logger.warning("ATV için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="ATV yayın adreslerine ulaşılamadı",
        )

    @staticmethod
    def _check_with_headers(url: str) -> bool:
        """Referer başlığı ile URL'yi test eder."""
        try:
            r = requests.get(
                url,
                timeout=10,
                stream=True,
                allow_redirects=True,
                headers=ATV_HEADERS,
            )
            ok = r.status_code < 400
            r.close()
            return ok
        except requests.RequestException:
            return False
