"""Açılış sayfası - responsive grid, kategoriler, arama."""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QLabel,
    QPushButton, QScrollArea, QGridLayout, QButtonGroup, QSizePolicy,
)
from PyQt6.QtCore import Qt, pyqtSignal, QTimer
from src.core.models import Channel
from src.ui.widgets.channel_card import ChannelCard

# Kart boyutları
CARD_WIDTH = 140
CARD_HEIGHT = 150
GRID_SPACING = 12
MIN_MARGIN = 48  # sol + sağ kenar boşluğu


class HomePage(QWidget):
    """Kategori bazlı kanal listesi + responsive grid."""

    channel_selected = pyqtSignal(Channel)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._channels: list[Channel] = []
        self._current_category = "Tümü"
        self._cards: list[ChannelCard] = []
        self._category_buttons: dict[str, QPushButton] = {}
        self._last_col_count = 0
        self._resize_timer = QTimer(self)
        self._resize_timer.setSingleShot(True)
        self._resize_timer.timeout.connect(self._rebuild_grid)
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # İçerik için kenar boşluklu container
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(24, 20, 24, 20)
        content_layout.setSpacing(16)
        layout.addWidget(content)

        # ---- Header ----
        header = QHBoxLayout()
        title = QLabel("📺 TürkTV")
        title.setStyleSheet(
            "color: #00d4ff; font-size: 24px; font-weight: bold;"
        )
        header.addWidget(title)
        header.addStretch(1)

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("🔍 Kanal ara...")
        self.search_box.setMinimumWidth(200)
        self.search_box.setMaximumWidth(320)
        self.search_box.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
        )
        self.search_box.textChanged.connect(self._rebuild_grid)
        header.addWidget(self.search_box)
        content_layout.addLayout(header)

        # ---- Kategori çubuğu (yatay kaydırılabilir) ----
        self._category_scroll = QScrollArea()
        self._category_scroll.setWidgetResizable(True)
        self._category_scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        self._category_scroll.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self._category_scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self._category_scroll.setFixedHeight(48)
        self._category_scroll.setStyleSheet(
            "QScrollArea { background: transparent; border: none; }"
        )

        self._category_container = QWidget()
        self._category_container.setStyleSheet("background: transparent;")
        self._category_row = QHBoxLayout(self._category_container)
        self._category_row.setContentsMargins(0, 4, 0, 4)
        self._category_row.setSpacing(8)
        self._category_row.addStretch(1)
        self._category_scroll.setWidget(self._category_container)
        content_layout.addWidget(self._category_scroll)

        # ---- Grid (scroll) ----
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        self.scroll.setStyleSheet("QScrollArea { background: transparent; }")

        self.grid_container = QWidget()
        self.grid_container.setStyleSheet("background: transparent;")
        self.grid = QGridLayout(self.grid_container)
        self.grid.setSpacing(GRID_SPACING)
        self.grid.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )
        self.scroll.setWidget(self.grid_container)
        content_layout.addWidget(self.scroll, stretch=1)

    # ---- Responsive kolon hesabı ----

    def _calc_columns(self) -> int:
        """Mevcut pencere genişliğine göre kaç kolon sığacağını hesaplar."""
        available = self.width() - MIN_MARGIN
        if available <= 0:
            return 1
        # n kolon + (n-1) boşluk = available
        # n * CARD_WIDTH + (n-1) * GRID_SPACING = available
        # n = (available + GRID_SPACING) / (CARD_WIDTH + GRID_SPACING)
        n = (available + GRID_SPACING) // (CARD_WIDTH + GRID_SPACING)
        return max(1, int(n))

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        new_cols = self._calc_columns()
        if new_cols != self._last_col_count:
            # Debounce - pencere sürekli yeniden boyutlanırken çok fazla
            # rebuild yapmamak için 100ms bekle
            self._resize_timer.start(100)

    # ---- Veri ----

    def set_channels(self, channels: list[Channel]) -> None:
        self._channels = channels
        self._rebuild_categories()
        self._rebuild_grid()

    def _rebuild_categories(self) -> None:
        for btn in self._category_buttons.values():
            self._category_row.removeWidget(btn)
            btn.deleteLater()
        self._category_buttons.clear()

        categories = ["Tümü"] + sorted({c.category for c in self._channels})
        group = QButtonGroup(self)
        group.setExclusive(True)

        for cat in categories:
            btn = QPushButton(cat)
            btn.setCheckable(True)
            btn.setChecked(cat == "Tümü")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda _, c=cat: self._select_category(c))
            self._category_buttons[cat] = btn
            group.addButton(btn)
            self._category_row.addWidget(btn)

    def _select_category(self, category: str) -> None:
        self._current_category = category
        self._rebuild_grid()

    def _rebuild_grid(self) -> None:
        # Grid'i temizle
        while self.grid.count():
            item = self.grid.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()
        self._cards.clear()

        # Filtrele
        text = self.search_box.text().strip().lower()
        filtered = self._channels
        if self._current_category != "Tümü":
            filtered = [
                c for c in filtered if c.category == self._current_category
            ]
        if text:
            filtered = [c for c in filtered if text in c.name.lower()]

        cols = self._calc_columns()
        self._last_col_count = cols

        for i, ch in enumerate(filtered):
            card = ChannelCard(ch)
            card.clicked_channel.connect(self.channel_selected.emit)
            self.grid.addWidget(card, i // cols, i % cols)
            self._cards.append(card)

        if not filtered:
            empty = QLabel("Kanal bulunamadı")
            empty.setStyleSheet("color: #6b7a9e; font-size: 14px;")
            self.grid.addWidget(empty, 0, 0)
