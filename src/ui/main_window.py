"""Ana pencere - HomePage ↔ PlayerPage arası geçiş + async URL fetch."""
from PyQt6.QtWidgets import QMainWindow, QStackedWidget
from src.core.channel_order import ChannelOrderManager
from src.core.config_manager import ConfigManager
from src.core.models import Channel
from src.core.paths import resource_path
from src.player.controller import PlayerController
from src.providers.registry import get_provider, list_providers
from src.ui.widgets.home_page import HomePage
from src.ui.widgets.player_page import PlayerPage
from src.ui.widgets.stream_loader import StreamLoader
from src.utils.logger import get_logger

logger = get_logger(__name__)


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("TürkTV Player")
        self.resize(1280, 720)

        self.config = ConfigManager()
        self.player = PlayerController()
        self.order_manager = ChannelOrderManager()
        self._current_worker: StreamLoader | None = None

        self._build_ui()
        self._load_theme()
        self._load_channels()

    def _build_ui(self) -> None:
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.home_page = HomePage()
        self.home_page.channel_selected.connect(self._on_channel_selected)
        self.stack.addWidget(self.home_page)

        self.player_page = PlayerPage(self.player)
        self.player_page.back_requested.connect(self._on_back)
        self.stack.addWidget(self.player_page)

        self.stack.setCurrentWidget(self.home_page)

    def _load_theme(self) -> None:
        qss_path = resource_path("src/ui/themes/dark.qss")
        if qss_path.exists():
            self.setStyleSheet(qss_path.read_text(encoding="utf-8"))

    def _load_channels(self) -> None:
        channels: list[Channel] = []
        for cls in list_providers():
            channels.append(
                Channel(
                    id=cls.key,
                    name=cls.display_name,
                    provider_key=cls.key,
                    category=getattr(cls, "category", "Genel"),
                    logo_url=getattr(cls, "logo_url", None),
                )
            )
        self.order_manager.ensure_initialized(c.provider_key for c in channels)
        channels = self.order_manager.sort(channels)
        self.home_page.set_channels(channels)

    def _cancel_worker(self) -> None:
        """Çalışan worker'ı iptal et ve referansı temizle."""
        if self._current_worker is not None:
            try:
                self._current_worker.cancel()
            except Exception as e:
                logger.warning("Worker iptal hatası: %s", e)
        self._current_worker = None

    def _on_channel_selected(self, channel: Channel) -> None:
        logger.info("Kanal seçildi: %s", channel.name)
        # Önce eski worker'ı iptal et
        self._cancel_worker()

        provider = get_provider(channel.provider_key)
        if not provider:
            logger.error("Provider bulunamadı: %s", channel.provider_key)
            self.player_page.set_channel(channel)
            self.player_page.show_error("Kanal sağlayıcısı bulunamadı")
            self.stack.setCurrentWidget(self.player_page)
            return

        # Player sayfasını aç, yükleme durumunu göster
        self.player_page.set_channel(channel)
        self.player_page.show_loading(f"{channel.name} bağlanıyor...")
        self.stack.setCurrentWidget(self.player_page)

        # URL'yi arka planda al
        worker = StreamLoader(provider, self)
        self._current_worker = worker
        worker.result_ready.connect(
            lambda s, u, w=worker: self._on_url_ready(s, u, w)
        )
        worker.finished.connect(worker.deleteLater)
        worker.start()

    def _on_url_ready(self, success: bool, url_or_error: str,
                      worker: StreamLoader) -> None:
        # Worker bu arada iptal edilmişse (başka kanal seçildiyse) yoksay
        if worker is not self._current_worker:
            logger.debug("Bayat sonuç yoksayıldı")
            return

        if success:
            self.player_page.play(url_or_error)
        else:
            logger.warning("Yayın açılamadı: %s", url_or_error)
            self.player_page.show_error(url_or_error)

    def _on_back(self) -> None:
        logger.info("Ana sayfaya dönülüyor")
        self._cancel_worker()
        self.player.stop()
        self.stack.setCurrentWidget(self.home_page)
