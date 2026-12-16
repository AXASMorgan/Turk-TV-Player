"""Frozen exe ve dev ortamında çalışan yol yardımcıları."""
import os
import sys
from pathlib import Path


def is_frozen() -> bool:
    """PyInstaller paketi olarak mı çalışıyor?"""
    return getattr(sys, "frozen", False)


def resource_path(relative: str) -> Path:
    """Paketlenmiş salt-okunur kaynağa (assets, qss, channels.json) yol."""
    if is_frozen():
        base = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
    else:
        base = Path(__file__).resolve().parents[2]
    return base / relative


def user_data_dir() -> Path:
    """Kullanıcıya yazılabilir veri klasörü (settings, loglar)."""
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA", Path.home())) / "TurkTVPlayer"
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support" / "TurkTVPlayer"
    else:
        base = Path.home() / ".config" / "turktvplayer"
    base.mkdir(parents=True, exist_ok=True)
    return base
