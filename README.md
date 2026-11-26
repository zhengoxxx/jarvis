# jarvis

Голосовой ассистент. Озвучка — через [ElevenLabs](https://elevenlabs.io).

## Установка

```bash
pip install -r requirements.txt
export ELEVENLABS_API_KEY=...   # ключ: elevenlabs.io → Profile → API Keys
```

## Использование

```bash
python -m jarvis voices                       # список голосов
python -m jarvis say "Привет, я Джарвис"      # → out.mp3
python -m jarvis say "Привет" --voice <id> -o hello.mp3
```

Из кода:

```python
from jarvis import tts
tts.speak_to_file("Добрый день, сэр", "hello.mp3")
audio = tts.synthesize("Текст")  # bytes (mp3)
```
