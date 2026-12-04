# Голос и распознавание речи

## Распознавание речи

| Маршрут | Цена | Особенности |
|---|---|---|
| **Vibi `scribe_v2`** — основной | около 15 кредитов за минуту; при цене пакетов на 04.12.2026 это примерно 0,04–0,06 ₽ за минуту, час около 3 ₽ | ответ за ~1 с, таймкоды каждого слова, разделение по спикерам, файл до 90 МБ |
| OpenRouter `openai/whisper-large-v3-turbo` — запасной | см. прайс OpenRouter | на длинных файлах может пропускать целые фразы: режь на куски и перепроверяй паузы |
| PlusVibe `whisper-large-v3-turbo` | 0,02 ₽ за минуту | формат OpenAI, файл до 50 МБ |
| PlusVibe `gigaam-v3` | 0,42 ₽ за минуту | модель для русского языка |
| PlusVibe `speech-to-text` (Scribe v3) | 0,65 ₽ за минуту | слова с таймкодами |
| PlusVibe `gpt-4o-transcribe-diarize` | 3,59 ₽ за минуту | разделение по спикерам |

Порядок: Vibi → OpenRouter Whisper → PlusVibe.

Vibi, отправка и опрос:

```bash
curl -s https://api.vibi.pro/v1/speech-to-text \
  -H "xi-api-key: $VIBI_API_KEY" \
  -F "file=@audio.mp3" -F "language_code=ru" -F "model_id=scribe_v2" \
  -F "timestamps_granularity=word" -F "diarize=false"
# → номер задачи; статус: GET https://api.vibi.pro/v1/speech-to-text/{task_id}
```

OpenRouter Whisper:

```bash
curl -s https://openrouter.ai/api/v1/audio/transcriptions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -F "model=openai/whisper-large-v3-turbo" -F "language=ru" \
  -F "response_format=verbose_json" -F "file=@audio.mp3"
```

Правила:

- язык всегда указывай явно. Без него русская речь местами превращается в английский перевод;
- `nvidia/nemotron-3.5-transcribe` для русского не бери: у нас он дважды посреди файла переходил на английский;
- из видео сначала достань звук: `ffmpeg -i video.mp4 -vn -ac 1 -ar 16000 -b:a 64k audio.mp3`;
- для субтитров бери таймкоды слов, а не делай их на глаз.

## Озвучка текста

| Маршрут | Цена | Когда |
|---|---|---|
| **Kie.ai** ElevenLabs `v4 turbo` / `v4` / `multilingual v2` | $0,028 / $0,056 / $0,06 за 1000 знаков (04.12.2026) | готовые голоса из библиотеки ElevenLabs, массовая озвучка |
| **Vibi**, модели `eleven_v4`, `eleven_multilingual_v2` | 1 кредит за символ, примерно $0,035–0,05 за 1000 знаков | готовые голоса и свой клон голоса, черновики |
| Vibi, MiniMax `speech-2.8-turbo` | в кредитах | запасной голос |
| **Официальный ElevenLabs** | по тарифу ElevenLabs | свой клонированный голос в лучшем качестве, словари произношения, таймкоды слов |

Vibi:

```bash
curl -s "https://api.vibi.pro/v1/text-to-speech/<voice_id>" \
  -H "xi-api-key: $VIBI_API_KEY" -H "Content-Type: application/json" \
  -d '{"text":"Привет! Это проверка голоса.","model_id":"eleven_v4","language_code":"ru","provider":"elevenlabs",
       "voice_settings":{"stability":0.5,"similarity_boost":0.75,"speed":1.0}}'
# → номер задачи; статус: GET https://api.vibi.pro/v1/history/{id}; готовый файл в result.audio_url
```

Что важно:

- на Vibi обязательно `language_code`, иначе русский текст читается с акцентом;
- словари произношения, фонетическая запись и теги в квадратных скобках на Vibi не работают. Трудные и английские слова пиши так, как они звучат по-русски («Гитхаб», «Пайтон»), ударение ставь знаком ударения над гласной;
- числа и сокращения пиши словами;
- транскрипт с таймкодами при озвучке на Vibi стоит +15 % (`"export_transcript": true`);
- при ошибке задачи кредиты возвращаются.

Наш опыт: для своего клонированного голоса разница между Vibi и официальным ElevenLabs слышна, официальный лучше. Для готовых библиотечных голосов Vibi достаточно.

## Смена голоса в записи и дубляж

- Vibi `POST /v1/voice-changer` (модель `eleven_multilingual_sts_v2`): около 1000 кредитов за минуту. Статус `GET /v1/voice-changer/history/{task_id}`.
- Vibi AI Dubbing: 50 кредитов за секунду исходника, списывается сразу. Долго отвечает на загрузке, повторная отправка создаёт вторую платную задачу.

## Клон голоса

Клонируй только свой голос или голос человека, который дал согласие. Запиши 1–2 минуты чистой речи без музыки и эха. Для лучшего качества делай клон на официальном ElevenLabs.

## Музыка

- PlusVibe `suno:white`: 6,60 ₽ за трек; `lyria-3-5:white`: 8,13 ₽ (04.12.2026).
- Kie.ai: Suno $0,06 за трек, разделение на дорожки $0,05–0,25 (04.12.2026).
