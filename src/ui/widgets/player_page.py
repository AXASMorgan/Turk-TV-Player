"""Video oynatma sayfası - FontAwesome ikonlu modern kontroller."""
import sys
import qtawesome as qta
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
    QSlider, QFrame, QSizePolicy, QStackedWidget,
)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QSize
from PyQt6.QtGui import QShortcut, QKeySequence, QCursor
from src.core.models import Channel
from src.player.controller import PlayerController
from src.utils.logger import get_logger

logger = get_logger(__name__)

COLOR_TEXT = "#e6e6e6"
COLOR_ACCENT = "#00d4ff"
COLOR_ACCENT_HOVER = "#33ddff"
COLOR_ACCENT_PRESS = "#00a8cc"
COLOR_HOVER = "#1f2b4d"
COLOR_BG = "#0f0f1e"


def _make_icon_button(icon_name: str, tooltip: str,
                      size: int = 36, icon_size: int = 15) -> QPushButton:
    btn = QPushButton()
    btn.setFixedSize(size, size)
    btn.setCursor(Qt.CursorShape.PointingHandCursor)
    btn.setToolTip(tooltip)
    btn.setIcon(qta.icon(icon_name, color=COLOR_TEXT, color_active=COLOR_ACCENT))
    btn.setIconSize(QSize(icon_size, icon_size))
    btn.setStyleSheet(f"""
        QPushButton {{
            background-color: transparent;
            border: none;
            border-radius: {size // 2}px;
        }}
        QPushButton:hover {{ background-color: {COLOR_HOVER}; }}
        QPushButton:pressed {{ background-color: {COLOR_ACCENT}; }}
    """)
    return btn


class PlayerPage(QWidget):
    """Video alanı + üst/alt kontrol çubukları + durum katmanı."""

    back_requested = pyqtSignal()

    def __init__(self, controller: PlayerController,
                 parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.controller = controller
        self._channel: Channel | None = None
        self._attached = False
        self._pending_url: str | None = None

        self._hide_timer = QTimer(self)
        self._hide_timer.setSingleShot(True)
        self._hide_timer.timeout.connect(self._hide_controls)

        self._cursor_timer = QTimer(self)
        self._cursor_timer.timeout.connect(self._check_cursor)
        self._last_pos = QCursor.pos()

        self._build_ui()
        self._setup_shortcuts()

    # ---------- UI ----------

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Top bar
        self._top_bar = QFrame()
        self._top_bar.setStyleSheet(f"QFrame {{ background-color: {COLOR_BG}; }}")
        self._top_bar.setFixedHeight(52)
        top_layout = QHBoxLayout(self._top_bar)
        top_layout.setContentsMargins(10, 6, 10, 6)
        top_layout.setSpacing(12)

        self.back_button = _make_icon_button(
            "fa6s.xmark", "Ana Sayfa (ESC)", 36, 15
        )
        self.back_button.clicked.connect(self.back_requested.emit)
        top_layout.addWidget(self.back_button)

        self.title_label = QLabel("—")
        self.title_label.setStyleSheet(
            f"color: {COLOR_TEXT}; font-size: 15px; font-weight: 600;"
        )
        top_layout.addWidget(self.title_label)

        self.category_badge = QLabel("")
        self.category_badge.setStyleSheet(f"""
            QLabel {{
                background-color: {COLOR_ACCENT};
                color: #0a0a1a;
                border-radius: 10px;
                padding: 2px 10px;
                font-size: 11px;
                font-weight: 600;
            }}
        """)
        self.category_badge.setVisible(False)
        top_layout.addWidget(self.category_badge)
        top_layout.addStretch(1)
        layout.addWidget(self._top_bar)

        # Video stack: page 0 = video, page 1 = status label
        self._video_stack = QStackedWidget()
        self._video_stack.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding
        )

        self._video_frame = QFrame()
        self._video_frame.setStyleSheet("QFrame { background-color: #000; }")
        self._video_frame.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding
        )
        self._video_stack.addWidget(self._video_frame)  # index 0

        self._status_label = QLabel()
        self._status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._status_label.setWordWrap(True)
        self._status_label.setStyleSheet(f"""
            QLabel {{
                background-color: {COLOR_BG};
                color: {COLOR_TEXT};
                font-size: 16px;
                padding: 40px;
            }}
        """)
        self._video_stack.addWidget(self._status_label)  # index 1

        self._video_stack.setCurrentIndex(1)
        layout.addWidget(self._video_stack, stretch=1)

        # Bottom bar
        self._bottom_bar = QFrame()
        self._bottom_bar.setStyleSheet(f"QFrame {{ background-color: {COLOR_BG}; }}")
        self._bottom_bar.setFixedHeight(60)
        bottom_layout = QHBoxLayout(self._bottom_bar)
        bottom_layout.setContentsMargins(14, 8, 14, 8)
        bottom_layout.setSpacing(8)

        self.play_button = QPushButton()
        self.play_button.setFixedSize(44, 44)
        self.play_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.play_button.setToolTip("Oynat / Duraklat (Space)")
        self.play_button.setIconSize(QSize(18, 18))
        self.play_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLOR_ACCENT};
                border: none;
                border-radius: 22px;
            }}
            QPushButton:hover {{ background-color: {COLOR_ACCENT_HOVER}; }}
            QPushButton:pressed {{ background-color: {COLOR_ACCENT_PRESS}; }}
            QPushButton:disabled {{ background-color: #2a3a5e; }}
        """)
        self.play_button.clicked.connect(self._toggle_pause)
        bottom_layout.addWidget(self.play_button)

        self.stop_button = _make_icon_button("fa6s.stop", "Durdur", 36, 14)
        self.stop_button.clicked.connect(self._stop)
        bottom_layout.addWidget(self.stop_button)

        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.VLine)
        sep.setStyleSheet("QFrame { background-color: #2a3a5e; max-width: 1px; }")
        sep.setFixedWidth(1)
        bottom_layout.addWidget(sep)
        bottom_layout.addSpacing(4)

        self.mute_button = _make_icon_button(
            "fa6s.volume-high", "Sessize Al (M)", 36, 14
        )
        self.mute_button.clicked.connect(self._toggle_mute)
        bottom_layout.addWidget(self.mute_button)

        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(80)
        self.volume_slider.setFixedWidth(120)
        self.volume_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                height: 4px; background: #2a3a5e; border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {COLOR_ACCENT};
                width: 12px; height: 12px;
                margin: -4px 0; border-radius: 6px;
            }}
            QSlider::handle:horizontal:hover {{ background: {COLOR_ACCENT_HOVER}; }}
            QSlider::sub-page:horizontal {{
                background: {COLOR_ACCENT}; border-radius: 2px;
            }}
        """)
        self.volume_slider.valueChanged.connect(self._on_volume_changed)
        bottom_layout.addWidget(self.volume_slider)

        self.volume_label = QLabel("80%")
        self.volume_label.setFixedWidth(36)
        self.volume_label.setStyleSheet(f"color: {COLOR_TEXT}; font-size: 11px;")
        bottom_layout.addWidget(self.volume_label)

        bottom_layout.addStretch(1)

        self.fullscreen_button = _make_icon_button(
            "fa6s.expand", "Tam Ekran (F11)", 36, 14
        )
        self.fullscreen_button.clicked.connect(self._toggle_fullscreen)
        bottom_layout.addWidget(self.fullscreen_button)

        layout.addWidget(self._bottom_bar)

        self._set_play_icon(True)
        self._set_mute_icon()
        self._set_controls_enabled(False)

    # ---------- İkonlar ----------

    def _set_play_icon(self, playing: bool) -> None:
        icon_name = "fa6s.pause" if playing else "fa6s.play"
        self.play_button.setIcon(qta.icon(icon_name, color="#0a0a1a"))

    def _set_mute_icon(self) -> None:
        muted = self.controller.is_muted()
        value = self.volume_slider.value()
        if muted or value == 0:
            icon_name = "fa6s.volume-xmark"
        elif value < 50:
            icon_name = "fa6s.volume-low"
        else:
            icon_name = "fa6s.volume-high"
        self.mute_button.setIcon(
            qta.icon(icon_name, color=COLOR_TEXT, color_active=COLOR_ACCENT)
        )

    def _set_fullscreen_icon(self, fullscreen: bool) -> None:
        if fullscreen:
            self.fullscreen_button.setIcon(qta.icon(
                "fa6s.compress", color=COLOR_TEXT, color_active=COLOR_ACCENT
            ))
            self.fullscreen_button.setToolTip("Pencere (F11)")
        else:
            self.fullscreen_button.setIcon(qta.icon(
                "fa6s.expand", color=COLOR_TEXT, color_active=COLOR_ACCENT
            ))
            self.fullscreen_button.setToolTip("Tam Ekran (F11)")

    def _set_controls_enabled(self, enabled: bool) -> None:
        self.play_button.setEnabled(enabled)
        self.stop_button.setEnabled(enabled)
        self.mute_button.setEnabled(enabled)
        self.volume_slider.setEnabled(enabled)
        self.fullscreen_button.setEnabled(enabled)

    # ---------- Kısayollar ----------

    def _setup_shortcuts(self) -> None:
        for key, slot in [
            (Qt.Key.Key_Escape, self.back_requested.emit),
            (Qt.Key.Key_F11, self._toggle_fullscreen),
            (Qt.Key.Key_F, self._toggle_fullscreen),
            (Qt.Key.Key_M, self._toggle_mute),
            (Qt.Key.Key_Space, self._toggle_pause),
            (Qt.Key.Key_Up, lambda: self._bump_volume(+5)),
            (Qt.Key.Key_Down, lambda: self._bump_volume(-5)),
        ]:
            sc = QShortcut(QKeySequence(key), self)
            sc.setContext(Qt.ShortcutContext.ApplicationShortcut)
            sc.activated.connect(slot)

    # ---------- Yaşam döngüsü ----------

    def set_channel(self, channel: Channel) -> None:
        self._channel = channel
        self.title_label.setText(channel.name)
        if channel.category:
            self.category_badge.setText(channel.category)
            self.category_badge.setVisible(True)
        else:
            self.category_badge.setVisible(False)

    def show_loading(self, message: str) -> None:
        """URL henüz hazır değilken gösterilir - VLC'ye dokunmaz."""
        self._pending_url = None
        self._attached = False
        self._status_label.setText(f"⏳ {message}")
        self._video_stack.setCurrentIndex(1)
        self._set_controls_enabled(False)
        self._show_controls()
        self._hide_timer.stop()

    def show_error(self, message: str) -> None:
        """URL alınamadığında gösterilir."""
        self._pending_url = None
        self._status_label.setText(
            f"✖ {message}\n\nBaşka bir kanal seçin veya ESC ile geri dönün."
        )
        self._video_stack.setCurrentIndex(1)
        self._set_controls_enabled(False)
        self._show_controls()
        self._hide_timer.stop()

    def play(self, url: str) -> None:
        """Video sayfasına geç, VLC'yi bağla ve oynat."""
        self._pending_url = url
        self._video_stack.setCurrentIndex(0)  # video page
        self._set_controls_enabled(True)
        self._show_controls()
        self._hide_timer.start(3000)
        # Video frame'in görünür olmasını bekle, sonra bağla + oynat
        QTimer.singleShot(0, self._attach_and_play)

    def _attach_and_play(self) -> None:
        self._attach_vlc()
        if self._pending_url:
            url = self._pending_url
            self._pending_url = None
            self._do_play(url)

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self._show_controls()
        if self._video_stack.currentIndex() == 0:
            self._hide_timer.start(3000)
        self._cursor_timer.start(100)

    def hideEvent(self, event) -> None:
        super().hideEvent(event)
        self._cursor_timer.stop()
        self._hide_timer.stop()

    # ---------- VLC ----------

    def _attach_vlc(self) -> None:
        vlc_player = self.controller.get_vlc_player()
        if not vlc_player or not self._video_frame:
            return
        self._video_frame.setAttribute(Qt.WidgetAttribute.WA_NativeWindow, True)
        win_id = int(self._video_frame.winId())
        if win_id == 0:
            logger.warning("Geçersiz winId - VLC bağlanamadı")
            return

        if sys.platform.startswith("win"):
            try:
                import ctypes
                GWL_STYLE = -16
                WS_CLIPCHILDREN = 0x02000000
                user32 = ctypes.windll.user32
                style = user32.GetWindowLongW(win_id, GWL_STYLE)
                if not (style & WS_CLIPCHILDREN):
                    user32.SetWindowLongW(
                        win_id, GWL_STYLE, style | WS_CLIPCHILDREN
                    )
                    logger.info("WS_CLIPCHILDREN eklendi")
            except Exception as e:
                logger.warning("WS_CLIPCHILDREN eklenemedi: %s", e)
            vlc_player.set_hwnd(win_id)
        elif sys.platform.startswith("linux"):
            vlc_player.set_xwindow(win_id)
        elif sys.platform == "darwin":
            vlc_player.set_nsobject(win_id)

        self._attached = True
        logger.info("VLC video çıkışı bağlandı (winId=%s)", win_id)

    def _do_play(self, url: str) -> None:
        self.controller.stop()
        self.controller.set_volume(self.volume_slider.value())
        headers = None
        if self._channel and self._channel.provider_key == "atv":
            headers = {
                "Referer": "https://www.atv.com.tr/",
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "Chrome/120.0.0.0 Safari/537.36"
                ),
            }
        self.controller.play(url, headers=headers)
        self._set_play_icon(True)

    # ---------- Kontroller ----------

    def _toggle_pause(self) -> None:
        if not self._attached:
            return
        playing = self.controller.toggle_pause()
        self._set_play_icon(playing)
        self._show_controls()
        self._hide_timer.start(3000)

    def _stop(self) -> None:
        if not self._attached:
            return
        self.controller.stop()
        self._set_play_icon(False)
        self._show_controls()
        self._hide_timer.start(3000)

    def _toggle_mute(self) -> None:
        if not self._attached:
            return
        self.controller.toggle_mute()
        self._set_mute_icon()
        self._show_controls()
        self._hide_timer.start(3000)

    def _on_volume_changed(self, value: int) -> None:
        if self.controller.is_muted() and value > 0:
            self.controller.toggle_mute()
        self.controller.set_volume(value)
        self.volume_label.setText(f"{value}%")
        self._set_mute_icon()

    def _bump_volume(self, delta: int) -> None:
        new_val = max(0, min(100, self.volume_slider.value() + delta))
        self.volume_slider.setValue(new_val)

    def _toggle_fullscreen(self) -> None:
        window = self.window()
        if window.isFullScreen():
            window.showNormal()
            self._set_fullscreen_icon(False)
        else:
            window.showFullScreen()
            self._set_fullscreen_icon(True)

    # ---------- Otomatik gizleme ----------

    def _show_controls(self) -> None:
        self._top_bar.setVisible(True)
        self._bottom_bar.setVisible(True)

    def _hide_controls(self) -> None:
        if self._video_stack.currentIndex() != 0:
            return  # status sayfasındayken gizleme
        if not self._cursor_over_ui():
            self._top_bar.setVisible(False)
            self._bottom_bar.setVisible(False)

    def _cursor_over_ui(self) -> bool:
        if not self.isVisible():
            return False
        for bar in (self._top_bar, self._bottom_bar):
            if not bar.isVisible():
                continue
            local = bar.mapFromGlobal(QCursor.pos())
            if bar.rect().contains(local):
                return True
        return False

    def _check_cursor(self) -> None:
        pos = QCursor.pos()
        if pos != self._last_pos:
            self._last_pos = pos
            if self._cursor_over_ui() or self._cursor_over_video():
                self._show_controls()
                if self._video_stack.currentIndex() == 0:
                    self._hide_timer.start(3000)

    def _cursor_over_video(self) -> bool:
        if not self._video_frame.isVisible():
            return False
        local = self._video_frame.mapFromGlobal(QCursor.pos())
        return self._video_frame.rect().contains(local)
