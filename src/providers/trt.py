"""TRT kanalları için provider - doğrudan m3u8 URL'leri."""
from src.core.models import StreamResult
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class TRT1Provider(ChannelProvider):
    key = "trt1"
    display_name = "TRT 1"
    category = "Ulusal"
    logo_url = "https://commons.wikimedia.org/wiki/Special:FilePath/TRT_1_logo.svg?width=200"

    # TRT'nin bilinen doğrudan HLS adresleri (öncelik sırasıyla)
    STREAM_URLS = [
        "https://tv-trt1.medya.trt.com.tr/master.m3u8",
        "https://tv-trt1.live.trt.com.tr/master.m3u8",
    ]

    def get_stream_url(self) -> StreamResult:
        """
        TRT 1'in canlı yayın URL'sini döndürür.
        Birden fazla adres dener; ilk başarılı olanı kullanır.
        """
        for url in self.STREAM_URLS:
            if self._is_reachable(url):
                logger.info("TRT 1 yayın URL'si hazır: %s", url)
                return StreamResult(success=True, url=url)

        logger.warning("TRT 1 için hiçbir yayın adresi erişilebilir değil")
        return StreamResult(
            success=False,
            error="TRT 1 yayın adreslerine ulaşılamadı",
        )

    @staticmethod
    def _is_reachable(url: str) -> bool:
        """URL'nin gerçekten yanıt verip vermediğini kontrol eder."""
        import requests

        try:
            resp = requests.head(
                url,
                timeout=5,
                allow_redirects=True,
                headers={"User-Agent": "Mozilla/5.0"},
            )
            return resp.status_code < 400
        except requests.RequestException:
            return False
