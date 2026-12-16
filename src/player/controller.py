"""VLC tabanlı oynatma denetleyicisi."""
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
            # Windows'ta VLC DLL'lerini bulmak için yol ekle
            if sys.platform == "win32":
                import os
                for candidate in (
                    r"C:\Program Files\VideoLAN\VLC",
                    r"C:\Program Files (x86)\VideoLAN\VLC",
                ):
                    if os.path.isdir(candidate):
                        if hasattr(os, "add_dll_directory"):
                            os.add_dll_directory(candidate)
                        break

            import vlc

            args = ["--quiet"]
            if sys.platform.startswith("linux"):
                # Wayland/X11 altında gömülü pencere için gerekli
                args.append("--vout=xcb_x11")

            self._instance = vlc.Instance(*args)
            self._player = self._instance.media_player_new()
            self._available = True
            logger.info("VLC motoru hazır (%s)", sys.platform)
        except Exception as e:
            logger.error("VLC başlatılamadı: %s", e)
            if sys.platform == "win32":
                logger.error(
                    "VLC kurulu mu? https://www.videolan.org/vlc/ adresinden indir."
                )

    @property
    def is_available(self) -> bool:
        return self._available

    def play(self, url: str) -> bool:
        if not self._player:
            return False
        self._paused = False
        media = self._instance.media_new(url)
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
