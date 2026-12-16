"""Ana pencere - QStackedWidget ile HomePage ↔ PlayerPage geçişi."""
from pathlib import Path
from PyQt6.QtWidgets import QMainWindow, QStackedWidget
from src.core.channel_order import ChannelOrderManager
from src.core.paths import resource_path
from src.core.config_manager import ConfigManager
from src.core.models import Channel
from src.player.controller import PlayerController
from src.providers.registry import get_provider, list_providers
from src.ui.widgets.home_page import HomePage
from src.ui.widgets.player_page import PlayerPage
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

        # Sıralama dosyasını hazırla (yoksa mevcut kanallarla oluştur)
        self.order_manager.ensure_initialized(
            c.provider_key for c in channels
        )
        # Sıralamayı uygula
        channels = self.order_manager.sort(channels)

        self.home_page.set_channels(channels)

    def _on_channel_selected(self, channel: Channel) -> None:
        logger.info("Kanal seçildi: %s", channel.name)
        try:
            provider = get_provider(channel.provider_key)
            if not provider:
                logger.error("Provider bulunamadı: %s", channel.provider_key)
                return
            result = provider.get_stream_url()
            if not result.success or result.drm_protected:
                logger.warning(
                    "Yayın açılamadı: %s", result.error or "DRM korumalı"
                )
                return
            self.player_page.set_channel(channel)
            self.stack.setCurrentWidget(self.player_page)
            self.player_page.play(result.url)
        except Exception as e:
            logger.exception("Kanal açılırken hata: %s", e)

    def _on_back(self) -> None:
        logger.info("Ana sayfaya dönülüyor")
        self.player.stop()
        self.stack.setCurrentWidget(self.home_page)
