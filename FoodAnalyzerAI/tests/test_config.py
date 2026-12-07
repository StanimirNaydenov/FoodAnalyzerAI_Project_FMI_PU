"""Тестове на конфигурационния модул и вградения Gemini API ключ."""

from app.config import AppConfig, DEFAULT_GEMINI_API_KEY, DEFAULT_GEMINI_MODEL


def test_default_api_key_is_embedded():
    cfg = AppConfig()
    assert cfg.gemini_api_key
    assert DEFAULT_GEMINI_API_KEY == "AQ.Ab8RN6KmnoN1DjZZ7RsR4Hkb4yzF8YSYGT6GnHnENyrwlboRKQ"


def test_resolve_model_accepts_known_and_rejects_unknown():
    cfg = AppConfig()
    assert cfg.resolve_model("gemini-2.5-pro") == "gemini-2.5-pro"
    assert cfg.resolve_model("  gemini-2.0-flash  ") == "gemini-2.0-flash"
    assert cfg.resolve_model("unknown-model-xyz") == DEFAULT_GEMINI_MODEL
    assert cfg.resolve_model(None) == DEFAULT_GEMINI_MODEL
