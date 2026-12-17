"""Async stream URL loader - UI thread'i bloklamaz."""
from PyQt6.QtCore import QThread, pyqtSignal
from src.providers.base import ChannelProvider
from src.utils.logger import get_logger

logger = get_logger(__name__)


class StreamLoader(QThread):
    """Arka planda provider.get_stream_url() çağırır."""

    result_ready = pyqtSignal(bool, str)  # (başarı, url_veya_hata)

    def __init__(self, provider: ChannelProvider, parent=None) -> None:
        super().__init__(parent)
        self._provider = provider
        self._cancelled = False

    def cancel(self) -> None:
        """İptal işareti koy - sonuç emit edilmez."""
        self._cancelled = True
        self.requestInterruption()

    def run(self) -> None:
        try:
            result = self._provider.get_stream_url()
            if self._cancelled:
                logger.debug("StreamLoader sonucu iptal edildi")
                return
            if result.success and not result.drm_protected:
                self.result_ready.emit(True, result.url or "")
            else:
                if result.drm_protected:
                    msg = "Bu yayın DRM korumalı olduğu için oynatılamıyor"
                else:
                    msg = result.error or "Yayın adresine ulaşılamadı"
                self.result_ready.emit(False, msg)
        except Exception as e:
            logger.exception("StreamLoader hata: %s", e)
            if not self._cancelled:
                self.result_ready.emit(False, f"Beklenmedik hata: {e}")
