"""Veri modelleri."""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Channel:
    id: str
    name: str
    category: str = "Genel"
    logo_url: Optional[str] = None
    provider_key: str = ""
    is_favorite: bool = False
    last_watched: Optional[str] = None


@dataclass
class StreamResult:
    success: bool
    url: Optional[str] = None
    error: Optional[str] = None
    drm_protected: bool = False
