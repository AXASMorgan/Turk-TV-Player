"""TürkTV Player - giriş noktası."""
import os
import sys
from pathlib import Path

# Wayland'de VLC pencere gömme X11 gerektirir; Qt'yi xcb'ye sabitle
if os.environ.get("XDG_SESSION_TYPE") == "wayland":
    os.environ.setdefault("QT_QPA_PLATFORM", "xcb")

sys.path.insert(0, str(Path(__file__).resolve().parent))

from src.main import main

if __name__ == "__main__":
    sys.exit(main())
