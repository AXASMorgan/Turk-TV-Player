"""Kanal kartı - logo + isim, tıklanabilir."""
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt, pyqtSignal, QUrl, QSize
from PyQt6.QtGui import QPixmap, QPainter
from PyQt6.QtNetwork import (
    QNetworkAccessManager, QNetworkRequest, QNetworkReply,
)
from src.core.logo_manager import LogoManager
from src.core.models import Channel
from src.utils.logger import get_logger

logger = get_logger(__name__)

_logo_manager: LogoManager | None = None


def _get_logo_manager() -> LogoManager:
    global _logo_manager
    if _logo_manager is None:
        _logo_manager = LogoManager()
    return _logo_manager


class ChannelCard(QWidget):
    """Logo ve isim gösteren, tıklanabilir kanal kartı."""

    clicked_channel = pyqtSignal(Channel)

    LOGO_SIZE = 72

    COLORS = [
        "#00d4ff", "#ff6b6b", "#4ecdc4", "#ffe66d",
        "#a8e6cf", "#ff8b94", "#c7ceea", "#ffa94d",
        "#8b5cf6", "#ec4899",
    ]

    def __init__(self, channel: Channel, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.channel = channel
        self._network: QNetworkAccessManager | None = None
        self._setup_ui()
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._load_logo()

    def _setup_ui(self) -> None:
        self.setObjectName("ChannelCard")
        self.setFixedSize(140, 150)
        self.setStyleSheet("""
            QWidget#ChannelCard {
                background-color: transparent;
                border-radius: 12px;
                border: 1px solid transparent;
            }
            QWidget#ChannelCard:hover {
                background-color: #1f2b4d;
                border: 1px solid #00d4ff;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 12, 8, 8)
        layout.setSpacing(6)

        self.avatar_label = QLabel()
        self.avatar_label.setFixedSize(self.LOGO_SIZE, self.LOGO_SIZE)
        self.avatar_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.avatar_label.setText(self._initials())
        self.avatar_label.setStyleSheet(f"""
            QLabel {{
                background-color: {self._color()};
                color: white;
                border-radius: {self.LOGO_SIZE // 2}px;
                font-size: 24px;
                font-weight: bold;
            }}
        """)
        layout.addWidget(
            self.avatar_label, alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.name_label = QLabel(self.channel.name)
        self.name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.name_label.setWordWrap(True)
        self.name_label.setStyleSheet(
            "color: #e6e6e6; font-size: 12px;"
        )
        self.name_label.setMaximumHeight(36)
        layout.addWidget(self.name_label)

    def _initials(self) -> str:
        parts = self.channel.name.split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[1][0]).upper()
        return self.channel.name[:2].upper()

    def _color(self) -> str:
        idx = hash(self.channel.name) % len(self.COLORS)
        return self.COLORS[idx]

    # ---------- Logo yükleme ----------

    def _load_logo(self) -> None:
        source = _get_logo_manager().get_source(self.channel.provider_key)
        if not source:
            return
        kind, src = source
        if kind == "local":
            self._load_local_logo(src)
        else:
            self._fetch_logo(src)

    def _load_local_logo(self, path: str) -> None:
        """Yerel dosyadan logo yükler. SVG için QSvgRenderer kullanır."""
        lower = path.lower()
        if lower.endswith(".svg"):
            pixmap = self._render_svg(path)
            if pixmap is None:
                logger.warning("SVG logo yüklenemedi: %s", path)
                return
            self._apply_logo(pixmap)
            return

        # PNG/JPG/WebP
        pixmap = QPixmap(path)
        if pixmap.isNull():
            logger.warning("Logo dosyası okunamadı: %s", path)
            return
        self._apply_logo(pixmap)

    @staticmethod
    def _render_svg(path: str, size: int = 72) -> QPixmap | None:
        """SVG'yi verilen boyutta QPixmap'e render eder."""
        try:
            from PyQt6.QtSvg import QSvgRenderer
        except ImportError:
            logger.warning(
                "PyQt6-Svg yüklü değil. SVG logo yüklenemez. "
                "Kurulum: pip install PyQt6-Svg"
            )
            return None

        renderer = QSvgRenderer(path)
        if not renderer.isValid():
            return None
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
        renderer.render(painter)
        painter.end()
        return pixmap

    def _apply_logo(self, pixmap: QPixmap) -> None:
        """Pixmap'i label'a yerleştirir - transparan arkaplan."""
        scaled = pixmap.scaled(
            self.LOGO_SIZE, self.LOGO_SIZE,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        self.avatar_label.setPixmap(scaled)
        self.avatar_label.setStyleSheet(
            "QLabel { background-color: transparent; "
            f"border-radius: {self.LOGO_SIZE // 2}px; padding: 0; }}"
        )

    def _fetch_logo(self, url: str) -> None:
        self._network = QNetworkAccessManager(self)
        request = QNetworkRequest(QUrl(url))
        request.setTransferTimeout(5000)
        request.setRawHeader(
            b"User-Agent",
            "Mozilla/5.0 (TurkTV Player)".encode("ascii"),
        )
        reply = self._network.get(request)
        reply.finished.connect(lambda: self._on_logo_ready(reply))

    def _on_logo_ready(self, reply: QNetworkReply) -> None:
        try:
            if reply.error() == QNetworkReply.NetworkError.NoError:
                data = bytes(reply.readAll())
                pixmap = QPixmap()
                if pixmap.loadFromData(data):
                    self._apply_logo(pixmap)
        finally:
            reply.deleteLater()

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked_channel.emit(self.channel)
            event.accept()
            return
        super().mousePressEvent(event)
