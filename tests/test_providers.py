"""Provider testleri."""
import pytest
from src.providers.registry import get_provider, list_providers
from src.core.models import StreamResult


def test_registry_returns_provider():
    """Registry'de kayıtlı bir provider alınabiliyor mu?"""
    provider = get_provider("trt1")
    assert provider is not None
    assert provider.key == "trt1"


def test_registry_unknown_key():
    """Bilinmeyen key None döndürmeli."""
    assert get_provider("olmayan_kanal") is None


def test_registry_lists_providers():
    """En az bir provider kayıtlı olmalı."""
    providers = list_providers()
    assert len(providers) >= 1


@pytest.mark.skip(reason="İnternet gerektirir - manuel çalıştırın")
def test_trt1_stream_url():
    """TRT 1 için gerçekten m3u8 URL'si alınabiliyor mu? (İnternet gerekir)"""
    provider = get_provider("trt1")
    result: StreamResult = provider.get_stream_url()
    assert result.success, f"Hata: {result.error}"
    assert result.url and ".m3u8" in result.url
