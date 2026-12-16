"""Uygulama başlatma mantığı."""
import sys
from PyQt6.QtWidgets import QApplication
from src.ui.main_window import MainWindow
from src.utils.logger import get_logger

logger = get_logger(__name__)


def main() -> int:
    logger.info("TürkTV Player başlatılıyor...")
    app = QApplication(sys.argv)
    app.setApplicationName("TürkTV Player")
    app.setOrganizationName("TurkTV")

    window = MainWindow()
    window.show()

    return app.exec()
