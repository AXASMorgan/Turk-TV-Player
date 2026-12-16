"""TürkTV Player - giriş noktası."""
import os
import sys
from pathlib import Path

# VLC 3.0.x Wayland'de gömülü videoyu desteklemediği için
# Qt'yi XWayland (xcb) backend'ine zorluyoruz.
if os.environ.get("XDG_SESSION_TYPE") == "wayland":
    os.environ.setdefault("QT_QPA_PLATFORM", "xcb")

sys.path.insert(0, str(Path(__file__).resolve().parent))

from src.main import main

if __name__ == "__main__":
    sys.exit(main())
