"""
Конфигурационен модул за приложението FoodAnalyzerAI.
ИД „Интеграция на ИИ в апликации“ — ФМИ, ПУ „Паисий Хилендарски“
Лектор: гл. ас. д-р Георги Пашев (http://gpashev.com)
"""

from __future__ import annotations
import os
from dataclasses import dataclass, field
from typing import Tuple


# Вграден Gemini API ключ за тестване с примерни Gemini модели (съгласно заданието)
DEFAULT_GEMINI_API_KEY = "AQ.Ab8RN6KmnoN1DjZZ7RsR4Hkb4yzF8YSYGT6GnHnENyrwlboRKQ"

DEFAULT_GEMINI_MODEL = "gemini-2.5-flash"

AVAILABLE_GEMINI_MODELS: Tuple[str, ...] = (
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.5-pro",
    "gemini-2.0-flash",
)

GEMINI_API_BASE_URL = "https://generativelanguage.googleapis.com/v1beta"


@dataclass(frozen=True)
class AppConfig:
    """Неизменяема (immutable) конфигурация на приложението."""

    gemini_api_key: str = field(
        default_factory=lambda: os.getenv("GEMINI_API_KEY", DEFAULT_GEMINI_API_KEY)
    )
    default_model: str = field(
        default_factory=lambda: os.getenv("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)
    )
    available_models: Tuple[str, ...] = AVAILABLE_GEMINI_MODELS
    api_base_url: str = GEMINI_API_BASE_URL
    request_timeout_seconds: float = 45.0
    max_upload_bytes: int = 10 * 1024 * 1024  # 10 MB
    allowed_mime_types: Tuple[str, ...] = (
        "image/jpeg",
        "image/png",
        "image/webp",
    )
    secret_key: str = field(
        default_factory=lambda: os.getenv("FLASK_SECRET_KEY", "fmi-pu-ai-integration-2026")
    )
    testing: bool = False

    def resolve_model(self, requested_model: str | None) -> str:
        """Връща валиден модел от списъка с разрешени модели или модела по подразбиране."""
        if requested_model:
            cleaned = requested_model.strip()
            if cleaned in self.available_models:
                return cleaned
        return self.default_model
