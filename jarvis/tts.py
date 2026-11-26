"""Озвучка текста через ElevenLabs Text-to-Speech API.

Настройки берутся из переменных окружения:
  ELEVENLABS_API_KEY   — API-ключ (обязательно)
  ELEVENLABS_VOICE_ID  — ID голоса (если не задан, берётся первый голос аккаунта)
  ELEVENLABS_MODEL_ID  — модель (по умолчанию eleven_multilingual_v2, понимает русский)
"""

from __future__ import annotations

import os
from pathlib import Path

import requests

API_URL = "https://api.elevenlabs.io/v1"
DEFAULT_MODEL = "eleven_multilingual_v2"


class ElevenLabsError(RuntimeError):
    pass


def _api_key() -> str:
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        raise ElevenLabsError("Не задан ELEVENLABS_API_KEY")
    return key


def _headers() -> dict[str, str]:
    return {"xi-api-key": _api_key()}


def list_voices() -> list[dict]:
    """Список голосов аккаунта: [{'voice_id': ..., 'name': ...}, ...]."""
    r = requests.get(f"{API_URL}/voices", headers=_headers(), timeout=30)
    if not r.ok:
        raise ElevenLabsError(f"{r.status_code}: {r.text}")
    return [{"voice_id": v["voice_id"], "name": v["name"]} for v in r.json()["voices"]]


def _voice_id(voice_id: str | None) -> str:
    voice_id = voice_id or os.environ.get("ELEVENLABS_VOICE_ID")
    if voice_id:
        return voice_id
    voices = list_voices()
    if not voices:
        raise ElevenLabsError("В аккаунте нет голосов")
    return voices[0]["voice_id"]


def synthesize(
    text: str,
    voice_id: str | None = None,
    model_id: str | None = None,
    output_format: str = "mp3_44100_128",
) -> bytes:
    """Превращает текст в аудио и возвращает байты (по умолчанию mp3)."""
    r = requests.post(
        f"{API_URL}/text-to-speech/{_voice_id(voice_id)}",
        params={"output_format": output_format},
        headers={**_headers(), "Content-Type": "application/json"},
        json={
            "text": text,
            "model_id": model_id or os.environ.get("ELEVENLABS_MODEL_ID", DEFAULT_MODEL),
        },
        timeout=120,
    )
    if not r.ok:
        raise ElevenLabsError(f"{r.status_code}: {r.text}")
    return r.content


def speak_to_file(text: str, path: str | Path = "out.mp3", **kwargs) -> Path:
    """Озвучивает текст и сохраняет его в файл."""
    path = Path(path)
    path.write_bytes(synthesize(text, **kwargs))
    return path
