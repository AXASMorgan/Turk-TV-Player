"""VLC tabanlı oynatma denetleyicisi."""
import os
import sys
from typing import Optional
from src.utils.logger import get_logger

logger = get_logger(__name__)


class PlayerController:
    def __init__(self) -> None:
        self._instance = None
        self._player = None
        self._available = False
        self._paused = False
        try:
            # ---- DLL dizinlerini ayarla (Windows) ----
            if sys.platform == "win32":
                base = None
                if getattr(sys, "frozen", False):
                    base = getattr(
                        sys, "_MEIPASS", os.path.dirname(sys.executable)
                    )
                    # Paketlenmiş DLL'ler burada
                    if os.path.isdir(base) and hasattr(os, "add_dll_directory"):
                        try:
                            os.add_dll_directory(base)
                            logger.info("DLL dizini (frozen): %s", base)
                        except Exception as e:
                            logger.warning("add_dll_directory hatası: %s", e)
                else:
                    # Geliştirme modu — sistem VLC'si
                    for candidate in (
                        r"C:\Program Files\VideoLAN\VLC",
                        r"C:\Program Files (x86)\VideoLAN\VLC",
                    ):
                        if os.path.isdir(candidate):
                            if hasattr(os, "add_dll_directory"):
                                os.add_dll_directory(candidate)
                                logger.info("VLC dizini: %s", candidate)
                            break

            import vlc

            args = ["--quiet"]
            if sys.platform.startswith("linux"):
                args.append("--vout=xcb_x11")
            elif sys.platform == "win32":
                # Windows'ta default D3D11 genelde çalışır; yine de açıkça belirt
                args.append("--vout=direct3d11")

            # ---- Frozen (paketlenmiş) modda plugin yolu ----
            if getattr(sys, "frozen", False):
                base = getattr(
                    sys, "_MEIPASS", os.path.dirname(sys.executable)
                )
                plugin_path = os.path.join(base, "vlc", "plugins")
                if os.path.isdir(plugin_path):
                    # Hem env var hem CLI argümanı — ikisi birlikte en sağlam
                    os.environ["VLC_PLUGIN_PATH"] = plugin_path
                    args.append(f"--plugin-path={plugin_path}")
                    logger.info("VLC plugin yolu: %s", plugin_path)
                else:
                    logger.warning(
                        "VLC plugin klasörü pakette yok: %s", plugin_path
                    )
                logger.info("_MEIPASS: %s", base)

            self._instance = vlc.Instance(*args)
            self._player = self._instance.media_player_new()
            self._available = True
            logger.info(
                "VLC motoru hazır (%s, %s)",
                sys.platform,
                vlc.libvlc_get_version(),
            )
        except Exception as e:
            logger.exception("VLC başlatılamadı: %s", e)

    @property
    def is_available(self) -> bool:
        return self._available

    def play(self, url: str, headers: dict | None = None) -> bool:
        if not self._player:
            return False
        self._paused = False
        self._player.stop()  # önceki oynatmayı temizle
        media = self._instance.media_new(url)
        if headers:
            for key, value in headers.items():
                media.add_option(f":http-{key.lower()}={value}")
        self._player.set_media(media)
        self._player.play()
        return True

    def stop(self) -> None:
        if self._player:
            self._player.stop()
            self._paused = False

    def toggle_pause(self) -> bool:
        if not self._player:
            return False
        if self._paused:
            self._player.play()
            self._paused = False
        else:
            self._player.pause()
            self._paused = True
        return not self._paused

    def set_volume(self, volume: int) -> None:
        if self._player:
            self._player.audio_set_volume(max(0, min(100, volume)))

    def toggle_mute(self) -> bool:
        if not self._player:
            return False
        self._player.audio_toggle_mute()
        return bool(self._player.audio_get_mute())

    def is_muted(self) -> bool:
        if not self._player:
            return False
        return bool(self._player.audio_get_mute())

    def get_vlc_player(self) -> Optional[object]:
        return self._player
