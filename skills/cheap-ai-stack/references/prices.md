# Что есть у каждого сервиса и сколько стоит

Сверка цен: **04.12.2026**. Цены у шлюзов меняются каждый день, у UnoRouter даже в течение часа. Перед платным запуском проверь живую цену:

```bash
python3 scripts/prices.py <часть имени модели>          # все публичные прайсы сразу
python3 scripts/prices.py seedance --only kie,yiciyuang  # только нужные сервисы
```

Скрипт читает 6 публичных прайсов без ключей: UnoRouter, Kie.ai, PoloAPI, Yiciyuang, IOOAI, PlusVibe. Цены Lingsuan, XTOKEN, Grsai, SCAPI, Boyesir, DMXAPI и Vibi видны только в кабинете или на странице сайта: ниже они записаны с датой.

**Как читать цены.**
- `$` доллары, `¥` юани, `₽` рубли. У китайских шлюзов «доллар» в кабинете часто означает внутреннюю единицу, равную юаню (так у PoloAPI). Для прикидки: ¥1 ≈ $0,14; курс рубля проверь сам.
- Текст: «вход / выход» за 1 млн токенов. Медиа: за картинку, секунду, ролик или запуск.
- «Группа» у шлюзов на движке New API (Yiciyuang, PoloAPI, IOOAI, Boyesir, DMXAPI) и у Lingsuan, XTOKEN выбирается при создании ключа в кабинете. Цена = базовая цена модели × множитель группы. Скрипт показывает самую дешёвую группу; часть групп бывает закрыта или нестабильна, поэтому первый запуск делай коротким.
- Если цена выглядит слишком низкой (например, ¥0,01 за 1 млн), это акция или ошибка прайса. Проверь коротким запросом и смотри списание в кабинете.

## Шпаргалка: где дешевле всего (04.12.2026)

| Задача | Дешевле всего | Цена | Запасной |
|---|---|---|---|
| Простой текст, разбор, перевод | UnoRouter `deepseek-v4-flash` | $0,009 / $0,018 | PlusVibe `deepseek-v4-flash-0731:free` и `glm-5.3-flash:free` бесплатно (30 млн токенов в день на аккаунт) |
| Бесплатно для проб | UnoRouter модели `:free` (149 штук) | 0, 1 запрос в минуту | PlusVibe `:free` |
| Claude Haiku 5.5 | XTOKEN | $0,018 / $0,09 (сверка 19.11) | UnoRouter $0,025 / $0,125 |
| Claude Sonnet 5.5 | Yiciyuang, группа `Claude特价渠道` | ¥0,40 / ¥2,00 | XTOKEN $0,36 / $1,80; UnoRouter $0,45 / $2,24 |
| Claude Opus 5.5 *(проверено 11.12)* | Yiciyuang, группа `Claude特价渠道` (`0,20×`) | ¥0,80 / ¥4,00 (`$0,120 / $0,600`) | Lingsuan `cc-aws` $0,468 / $2,340 (с `system`); Lingsuan `cc-max-企业级` $1,128 / $5,640 |
| Claude Fable 5.2 | XTOKEN, группа `Claude-Kiro` | $1,44 / $7,20 | UnoRouter $2,40 / $12; Yiciyuang ¥8,80 / ¥44 |
| GPT-6.2 Sol *(проверено 11.12)* | UnoRouter `CX-cent-2` (`0,0336×`) | $0,067 / $0,336 | Lingsuan `gpt-保不降智` $0,150 / $0,750; DMXAPI $1,50 / $7,50 |
| GPT-6.2 Astra *(проверено 11.12)* | Yiciyuang, группа `GPT特价渠道` (`0,18×`) | ¥1,44 / ¥7,20 (`$0,216 / $1,080`) | UnoRouter `gpt-pro-cent` $0,448 / $2,240 (с `X-Group`); DMXAPI $5,96 / $29,78 |
| Gemini 4 Neon | UnoRouter | $0,47 / $2,36 | XTOKEN $0,75 / $3,75; Yiciyuang ¥2,40 / ¥12 |
| Gemini 3.8 Flash | XTOKEN | $0,19 / $0,94 | UnoRouter $0,21 / $1,05; Kie.ai $0,225 / $1,125 |
| GLM-5.3 | UnoRouter | $0,063 / $0,20 | XTOKEN $0,40 / $1,40 |
| MiniMax-M4 *(проверено 11.12)* | Lingsuan `国模-openai协议` (`0,30×`) | ¥1,50 / ¥6,00 (`$0,225 / $0,900`) | UnoRouter $0,78 / $3,03 |
| Kimi K3.1 Pro *(проверено 11.12)* | UnoRouter `a7-supplier-id-579-7427` (`0,06×`) | $0,120 / $0,600 | без `reasoning_effort`, retry на `429` |
| Картинка GPT Image 2 / 2.5 | Yiciyuang `gpt-image-2` | ¥0,03 | UnoRouter $0,018–0,028; Grsai ¥0,03; Kie.ai $0,025–0,03 |
| Картинка Nano Banana 2.1 | Kie.ai 1K | $0,02 | UnoRouter $0,024; Yiciyuang ¥0,055; Grsai ¥0,06 |
| Картинка Seedream 5.5 | Kie.ai 1K | $0,018 | SCAPI ¥0,15 |
| Самая дешёвая картинка вообще | Kie.ai `z-image` | $0,004 | Kie.ai Seedream 5 Flash $0,016 |
| Видео Seedance 2.5 | IOOAI 480p | ¥0,233 за секунду | Yiciyuang ¥0,26–0,29 за секунду 480p; Boyesir ¥0,45/с 480p; SCAPI ¥0,6/с |
| Видео Seedance 2.0 mini | Kie.ai 480p | $0,012–0,019 за секунду | Kie.ai 720p $0,025–0,041/с |
| Видео Wan 3.0 | Kie.ai 480p | $0,04 за секунду | Grsai ¥0,135/с 480p; Boyesir ¥0,43/с 480p |
| Видео Omni Flash 1.2 (Google) | Kie.ai 360p | $0,02 за секунду (720p $0,045, 1080p $0,05) | SCAPI ¥0,2/с честный 1080p; SCAPI Google Omni ¥0,1/с |
| Видео Kling 3.0 / 4.0 | Kie.ai Kling 4.0 Flash 720p | $0,085 за секунду | SCAPI Kling 4.0 ¥0,2/с; Kie.ai Kling 3.0 Omni 720p $0,076/с |
| Видео Grok Imagine | Kie.ai 480p | $0,012 за секунду | SCAPI/Wuyinkeji ¥0,1/с |
| Видео Veo 3.1 | Kie.ai Lite 720p | $0,15 за ролик | Yiciyuang `veo3.1_fast` ¥0,10 |
| Говорящий человек из фото | SCAPI Google Omni 10 с + замена губ | ¥1 + ¥0,02/с | Kie.ai OmniHuman 2.0 $0,07/с |
| Замена губ под свой голос | SCAPI `video_digital_humans` | ¥0,02 за секунду | Kie.ai InfiniteTalk 480p $0,015/с, 720p $0,06/с |
| Озвучка ElevenLabs | Kie.ai `v4 turbo` | $0,028 за 1000 знаков | Vibi примерно $0,035–0,05 за 1000 знаков, зато свой клонированный голос |
| Распознавание речи | Vibi `scribe_v2` | около 15 кредитов за минуту | UnoRouter `whisper-large-v3-turbo:free`; Kie.ai $0,0015/мин (английский) |
| Музыка | Kie.ai Suno | $0,06 за трек | — |
| Эмбеддинги | UnoRouter `gemini-embedding-2:free` и другие `:free` | 0 | PoloAPI `text-embedding-3-small` ¥0,016 |

## UnoRouter — главный шлюз для текста

- Регистрация: `https://unorouter.com/register?aff=RjPc`. Цены в долларах, способы пополнения: `payments.md`.
- Что есть: 289 моделей. Текст 201 (Claude, GPT, Gemini, Grok, DeepSeek, GLM, Kimi, Qwen, MiniMax), картинки 56, эмбеддинги 29, бесплатных 149 (1 запрос в минуту на модель).
- Как считается цена: каталог уже показывает самую дешёвую группу на эту минуту. Цена меняется в течение дня: Sonnet 5.5 04.12 сначала стоил $0,12 / $0,60, а через несколько часов $0,45 / $2,24.
- Живые цены: `python3 scripts/uno_prices.py <модель>` или `scripts/prices.py <модель> --only uno`.

| Модель | Вход / выход за 1 млн, $ |
|---|---|
| `deepseek-v4-flash` | 0,009 / 0,018 |
| `glm-5.3-flash` | 0,017 / 0,052 |
| `claude-haiku-5-5` | 0,025 / 0,125 |
| `gpt-6.2-sol` | 0,046 / 0,23 |
| `glm-5.3` | 0,063 / 0,20 |
| `grok-4.7` | 0,10 / 0,30 |
| `gpt-6.2-astra` | 0,17 / 0,84 |
| `gemini-3.8-flash` | 0,21 / 1,05 |
| `kimi-k3.1-pro` | 0,21 / 1,07 |
| `claude-sonnet-5-5` | 0,45 / 2,24 |
| `gemini-4-neon` | 0,47 / 2,36 |
| `claude-opus-5.5` | 0,89 / 4,47 |
| `claude-fable-5.2` | 2,40 / 12,00 |

Картинки: `gpt-image-2.5-flare` $0,018, `gpt-image-2` $0,021, `gemini-nano-banana-2.1` $0,024, `flux.2-klein-9b` $0,0085. Эмбеддинги: `text-embedding-3-large` $0,036 за 1 млн, бесплатные `gemini-embedding-2:free`, `jina-embeddings-v5-omni-*:free`. Распознавание речи: `whisper-large-v3-turbo:free`.
- **Аудит подлинности 11.12.2026:** брать строго через `X-Group` / пиненный ключ (без этого `auto` уводит до `$40/1M`). Проверены и работают честно: `CX-cent-2-gpt-6.2-sol` ($0,067/$0,336, `99,8%`), `gpt-pro-cent-gpt-6.2-astra` ($0,448/$2,240, `100%`), `CC-duck-claude-opus-5.5` ($1,92/$9,60, `99,9%`), `a7-supplier-id-579-7427-kimi-k3.1-pro` ($0,12/$0,60, `85,6%`, без `reasoning_effort`). Дешёвые CN-группы для `astra`/`sol`, `claude-gg` и `glm-5.4` (`1128-5311`) — отбракованы (подмена / `503`).

## Yiciyuang (创艺坊) — самый дешёвый Claude, видео

- Регистрация: `https://api.yiciyuang.com/register?aff=W3q1`. Пополнение: Alipay или WeChat Pay.
- Что есть: 152 модели. Claude, GPT, Gemini, Grok, DeepSeek, GLM, Kimi; картинки GPT Image и Nano Banana; видео Seedance 2.0 и 2.5, Wan 3.0, MiniMax H3, Veo 3.1. 43 группы.
- Как считается цена: базовая цена × множитель группы, в юанях. Для текста нужен ключ «дешёвой» группы, для видео и картинок отдельный ключ группы `default`.
- Живые цены: `scripts/prices.py <модель> --only yiciyuang`.

| Модель | Цена | Группа |
|---|---|---|
| `claude-haiku-5-5` | ¥0,11 / ¥0,55 за 1 млн | `对话纯血渠道H` |
| `claude-sonnet-5-5` | ¥0,40 / ¥2,00 | `Claude特价渠道` |
| `claude-opus-5-5` | ¥0,76 / ¥3,80 | `对话特价渠道A` |
| `claude-fable-5-2` | ¥8,80 / ¥44,00 | `对话纯血渠道H` |
| `gpt-6.2-sol` | ¥0,36 / ¥1,80 | `对话特价渠道H` |
| `gpt-6.2-astra` | ¥1,44 / ¥7,20 | `对话特价渠道H` |
| `gemini-3.8-flash` | ¥0,37 / ¥1,84 | `对话特价渠道E` |
| `gemini-4-neon` | ¥2,40 / ¥12,00 | `对话特价渠道I` |
| `glm-5.3` | ¥1,52 / ¥5,32 | `限时特价国模A` |
| `deepseek-v4-flash-0731` | ¥0,19 / ¥0,76 | `限时特价国模A` |
| `gpt-image-2`, `gpt-image-2.5` | ¥0,03 за картинку | `ChatGPT2API 新号池` |
| `nano-banana-2.1` | ¥0,055 за картинку | `default` |
| Seedance 2.5, 480p | ¥0,26 (с лицом) и ¥0,29 (без лица) за секунду | `default` |
| Seedance 2.5 с лицом, фикс 720p | ¥5 за ролик | `default` |
| `Wan3.0` | ¥0,35 за запуск | `default` |
| `veo3.1_fast` | ¥0,10 за запуск | `default` |

- **Аудит подлинности 11.12.2026:** `GPT特价渠道` (`0,18×`, `¥1,44/¥7,20`) — подтверждённый `gpt-6.2-astra` (`99,8%`, чистый `in=9`); `Claude特价渠道` (`0,20×`, `¥0,80/¥4,00`) — подтверждённый `claude-opus-5-5` (`100%`, при `adaptive` теги `<thinking>` утекают в текст). Группы `对话特价渠道E` (`opus-5.5`), `满血渠道P`, `纯血渠道H` на 11.12 не работают (`403`/`502`), `对话特价渠道B` подмешивает Kiro-обёртку.

## XTOKEN — осторожно с подменами (сверка 11.12.2026)

- **Важно (11.12.2026):** `Claude-Kiro 0,18×` под именем `claude-opus-5-5` отдаёт китайский **`openpangu-2.0`** (`opus-5.5 = 0%`). `ChatGPT 超低特惠 0,06×` часто даёт `502` и провалил арифметику в `gpt-6.2-sol`. Для Opus и GPT надёжнее Yiciyuang / UnoRouter / Lingsuan.

- Регистрация: `https://www.xtokenmirror.com/register?aff=ZG5QGBUS7EBB`. Цены в долларах, способы пополнения: `payments.md`.
- Что есть: Claude, GPT, Gemini, Grok, DeepSeek, GLM, Kimi, картинки `gpt-image-2`. Список моделей с ценами в кабинете: раздел «Модели» (`/model-plaza`).
- Как считается цена: официальная цена × множитель группы. Группы (множитель): ChatGPT 超低特惠 0,06; ChatGPT 特惠 0,08; ChatGPT 稳定版 0,1; ChatGPT 不降智 0,16; ChatGPT-Pro20 0,2; ChatGPT azure 1,6; Claude-Kiro 0,18; Claude 逆向渠道 0,4; Claude AWS 逆向 0,6; Claude-Max20 超低特惠 0,8; Claude-Max 特价 1; Claude-Max20 无限制 1,2; Claude AWS-B 官转 3,5; Gemini 生图 0,06; Gemini CLI 0,25; Gemini 反重力 0,35; Gemini 官Key 2; Grok 0,05; Grok-Heavy 0,16; 国模 oai协议 0,05; 国模 高缓 0,15; gpt-image-2 生图 1.
- Фактические цены 04.12.2026, $ за 1 млн (вход / выход):

| Модель | Цена | Группа |
|---|---|---|
| `deepseek-v4-flash`, `deepseek-v4.1-flash` | 0,05 / 0,20 | 国模 |
| `glm-5.3-flash` | 0,05 / 0,17 | 国模 |
| `gpt-6.2-sol` | 0,12 / 0,60 | ChatGPT 超低特惠 |
| `gemini-3.8-flash` | 0,19 / 0,94 | Gemini CLI |
| `deepseek-v4-pro` | 0,23 / 0,68 | 国模 |
| `glm-5.3` | 0,40 / 1,40 | 国模 |
| `gpt-6.2-astra` | 0,48 / 2,40 | ChatGPT 超低特惠 |
| `gemini-4-neon` | 0,75 / 3,75 | Gemini CLI |
| `gemini-4-argon` | 1,00 / 5,00 | Gemini CLI |
| `claude-fable-5-2` | 1,44 / 7,20 | Claude-Kiro |
| `claude-haiku-5-5` (19.11) | 0,018 / 0,09 | Claude-Kiro |
| `claude-sonnet-5-5` (19.11) | 0,36 / 1,80 | Claude-Kiro |
| `claude-opus-5-5` (19.11) | 0,72 / 3,60 | Claude-Kiro |

## Lingsuan — Claude и GPT, картинки GPT Image

- Регистрация: `https://lingsuan.top/register?aff=3A6YJFN6WK6M`. Пополнение: Alipay или WeChat Pay, ¥100 = 100 кредитов.
- Что есть: GPT (Codex), Claude (Claude Code), Gemini, Grok, DeepSeek, GLM, Kimi, картинки GPT Image 2 до 4K. Прайс: `https://lingsuan.top/pricing` (после входа), монитор каналов `/monitor`.
- Как считается цена: официальная цена × множитель группы, в кредитах. Группы (множитель; картинка 1K / 2K / 4K в кредитах):

| Группа | Множитель | Картинка 1K / 2K / 4K |
|---|---|---|
| gpt-特惠 | 0,158 | 0,1 / 0,2 / 0,3 |
| gpt-稳定官池 | 0,2 | 0,1 / 0,2 / 0,3 |
| gpt-pro | 0,28 | 0,15 / 0,2 / 0,3 |
| gpt-vip专线 | 0,4 | — |
| gpt-保不降智 | 0,5 | — |
| gpt-一人一号 | 0,8 | — |
| gpt-官key | 1 | — |
| 国模-openai协议 | 0,3 | — |
| DeepSeek / GLM / Kimi 官key | 0,6 | — |
| gpt-image专用 | 1 | 0,1 / 0,15 / 0,268 |
| gpt-image2-原生4k | 1 | 0,2 / 0,2 / 0,3 |
| gpt-image-官key | 5 | 0,5 / 0,5 / 0,6 |
| cc-特惠 | 0,5 | — |
| cc-aws | 0,78 | — |
| cc-max-满血 | 1,55 | — |
| cc-max-企业级 | 1,88 | — |
| cc-max-蒸馏 | 2,2 | — |
| grok super | 0,5 | 0,15 / 0,15 / 0,3 |
| gemini-pro | 0,8 | 0,15 / 0,15 / 0,3 |
| gemini-ultra | 1 | — |
| gemini-官key | 3 | — |

Пример: `MiniMax-M4` в группе `国模-openai协议` (`0,30×`) стоит ¥1,50 / ¥6,00 за 1 млн (`$0,225 / $0,900`, `100%` по `aimodeltester`), а проверенные каналы Claude Opus 5.5 — `cc-aws` (`0,78×`, `100%`, нужен явный `system`) и `cc-max-企业级` (`1,88×`, `99,9%`, самый чистый; `cc-max-满血` сторонний API не пускает `403`, `cc-特惠` отдаёт `opus-4.8`/`mimo`). **Внимание по GPT (11.12.2026):** все 6 проверенных GPT-групп (`0,158×`..`1,00×`) отдают `gpt-6-luna` или **`gpt-6.2-sol`** вместо `gpt-6.2-astra`, а `0,20×`/`0,288×`/`0,40×` ещё и добавляют 4–5K Codex-токенов; чистый рабочий `gpt-6.2-sol` — группа `gpt-保不降智` (`0,50×`, `$0,150/$0,750`).

## PlusVibe — оплата рублями, бесплатные модели

- Регистрация: `https://plusvibeapi.ru/?ref=68E5PL9X`. Цены и оплата в рублях.
- Что есть: 112 текстовых моделей и 211 медиа-моделей: Claude, GPT, Gemini, Grok, DeepSeek, GLM, Kimi; картинки GPT Image, Nano Banana, Seedream, MiniMax, Wan; видео Seedance 2.0, Kling 3.0, Veo 3.1, Wan 3.0, Omni Flash, MiniMax; озвучка Gemini TTS; распознавание речи; поиск.
- Бесплатно: `glm-5.3-flash:free` и `deepseek-v4-flash-0731:free`, общий лимит 30 млн токенов в день на аккаунт.
- Как считается цена: у модели несколько вариантов, пиши `модель:вариант` (например `claude-sonnet-5.5:yellow-cursor`), иначе возьмётся вариант по умолчанию. Медиа: цены «от», точная цена: `GET /api/media/price-table?model=<модель:вариант>`.
- Живые цены: `scripts/prices.py <модель> --only plusvibe`.

| Модель | Цена | Вариант |
|---|---|---|
| `claude-haiku-5.5` | ₽3 / ₽13 за 1 млн | `sub5max` |
| `gpt-6.2-sol` | ₽4 / ₽17 | `yellow2` |
| `glm-5.3` | ₽4,78 / ₽15,02 | `mv` |
| `claude-sonnet-5.5` | ₽10 / ₽40 | `yellow-cursor` |
| `gpt-6.2-astra` | ₽14 / ₽66 | `yellow2` |
| `claude-opus-5.5` | ₽28,43 / ₽118,45 | `yellow-cursor` |
| `gpt-image-2-5` | от ₽1,15 за картинку | — |
| `nano-banana` | от ₽1,58 за картинку | — |
| `seedance-2-0-mini` | от ₽3,39 за секунду | — |
| `wan-3-0` | от ₽3,14 за секунду | — |
| `gemini-omni-flash-1-2` | от ₽2,26 за секунду | — |
| `kling-v3-omni` | от ₽7,99 за секунду | — |
| `veo-3.1` | от ₽18,86 за ролик | — |

## PoloAPI — Veo, Grok Video, Omni Flash, картинки

- Регистрация: `https://poloai.top/sign-up?aff=vdMC`. Пополнение: Alipay или WeChat Pay, «доллар» в кабинете = ¥1.
- Что есть: 303 модели в 63 группах. Claude, GPT, Gemini, Grok, GLM, Kimi; картинки GPT Image (группа `AIGC（生图/视频/音乐）`), Nano Banana; видео Veo 3.1, Grok Video, Omni Flash, Seedance 2.0; эмбеддинги; Whisper.
- Живые цены: `scripts/prices.py <модель> --only polo`.

| Модель | Цена | Группа |
|---|---|---|
| `claude-haiku-5-5` | ¥0,10 / ¥0,50 за 1 млн | `Claude-code稳定` |
| `claude-sonnet-5-5` | ¥2 / ¥10 | `Claude-code稳定` |
| `claude-opus-5-5` | ¥4 / ¥20 | `Claude-code稳定-A` |
| `gpt-6.2-sol` | ¥1,60 / ¥8 | `Codex-gpt` |
| `gemini-3.8-flash` | ¥0,60 / ¥3 | `低价福利` |
| `gpt-image-2-c` | ¥0,06 за картинку | `AIGC（生图/视频/音乐）` |
| `gemini-nano-banana-2.1-c` | ¥0,08 за картинку | `特价香蕉画图` |
| `omni_flash-10s` | ¥1 за ролик 10 с | `AIGC（生图/视频/音乐）` |
| `text-embedding-3-small` | ¥0,016 за 1 млн | `低价福利` |

## IOOAI — дешёвый Seedance 2.5 и Wan 3.0

- Регистрация: `https://console.iooai.cn/register?aff=7rGC`. Пополнение: Alipay или WeChat Pay.
- Что есть: 70 моделей, в основном видео и картинки: Seedance 2.0 и 2.5, Wan 3.0, Omni Flash, MiniMax H3, GPT Image 2.5 и 2.6. Одна группа `default`, цены в юанях.
- Живые цены: `scripts/prices.py <модель> --only iooai`.

| Модель | Цена |
|---|---|
| Seedance 2.5 по секундам, 480p (特惠版) | ¥0,233 за секунду |
| Seedance 2.5 по секундам, 720p | ¥0,303 за секунду |
| Seedance 2.0 mini 720p | ¥1,20 за ролик |
| Wan 3.0 480p / 720p / 1080p | ¥0,26 / ¥0,47 / ¥0,89 |
| MiniMax H3 | от ¥0,06 |
| GPT Image 2.5 / 2.6 | ¥0,08 за картинку |

## Kie.ai — самый большой каталог, понятные цены в долларах

- Сайт: `https://kie.ai`, прайс `https://kie.ai/pricing`. 1 кредит = $0,005. Регистрация: `https://kie.ai?ref=c651f5b69e58de314c0b14ed2a999c36`.
- Что есть: 710 позиций прайса. Видео: Seedance 2.0 mini и 2.5, Kling 3.0 и 4.0, Veo 3.1, Wan 2.2–3.0, Hailuo 2.3, Grok Imagine, HappyHorse, Omni Flash 1.1 и 1.2, LTX 2.5. Аватары и губы: Kling AI Avatar, InfiniteTalk, OmniHuman, Volcengine. Картинки: Nano Banana, GPT Image 2–2.6, Seedream 5 и 5.5, Flux 2, z-image, Kling Image, MiniMax H3, Midjourney. Голос: ElevenLabs, Gemini TTS, Seed Audio. Музыка Suno. Текст: Claude, GPT, Gemini, Grok, DeepSeek, Kimi.
- Живые цены: `scripts/prices.py <модель> --only kie` (публичный прайс, без ключа).

| Модель | Цена |
|---|---|
| `z-image` | $0,004 за картинку |
| Seedream 5 Flash | $0,016 за картинку |
| Seedream 5.5, 1K / 2K | $0,018 / $0,0315 |
| Nano Banana 2.1 1K, Nano Banana 2 lite | $0,02 |
| Nano Banana 2, 1K / 2K / 4K | $0,04 / $0,06 / $0,09 |
| Nano Banana Pro, 1–2K / 4K | $0,09 / $0,12 |
| GPT Image 2.6 economy 1K | $0,025 |
| GPT Image 2 и 2.5, 1K / 2K / 4K | $0,03 / $0,05 / $0,08 |
| Flux 2 Pro 1K | $0,025 |
| Seedance 2.0 mini, 480p / 720p | $0,012–0,019 / $0,025–0,041 за секунду |
| Seedance 2.5 Flash, 480p / 720p | $0,058–0,093 / $0,128–0,205 за секунду |
| Seedance 2.5, 480p / 720p / 1080p | $0,085–0,14 / $0,19–0,315 / $0,475–0,79 за секунду |
| Wan 3.0, 480p / 720p / 1080p | $0,04 / $0,08 / $0,16 за секунду |
| Omni Flash 1.2, 360p / 720p / 1080p / 4K | $0,02 / $0,045 / $0,05 / $0,11 за секунду |
| Grok Imagine видео, 480p / 720p / 1080p | $0,012 / $0,0225 / $0,04 за секунду |
| Kling 3.0 Omni, 720p / 1080p | $0,076 / $0,10 за секунду (со звуком $0,10 / $0,126) |
| Kling 4.0 Flash 720p | $0,085 за секунду |
| Kling 4.0, 720p / 1080p / 4K | $0,14 / $0,21 / $0,50 за секунду |
| HappyHorse 1.1, 720p / 1080p | $0,11 / $0,145 за секунду |
| Veo 3.1 Lite / Fast / Quality, 720p | $0,15 / $0,30 / $1,25 за ролик |
| Hailuo 2.3 Standard 6 с 768p | $0,15 за ролик |
| InfiniteTalk (губы), 480p / 720p | $0,015 / $0,06 за секунду |
| Kling AI Avatar, 720p / 1080p | $0,05 / $0,10 за секунду |
| OmniHuman 2.0 аватар 720p | $0,07 за секунду |
| ElevenLabs v4 turbo / v4 / multilingual v2 | $0,028 / $0,056 / $0,06 за 1000 знаков |
| Suno, трек | $0,06 |
| Claude Haiku / Sonnet / Opus 5.5 | $0,06 / $0,30; $0,80 / $4; $1,60 / $8 за 1 млн |
| Gemini 3.8 Flash | $0,225 / $1,125 за 1 млн |

## Grsai — Agnes Video, Wan 3.0, картинки

- Кабинет: `https://grsai.ai` (реферальной программы в кабинете нет), список моделей `https://grsai.ai/models`. Пополнение: Alipay или WeChat Pay. Цена в кредитах: ¥1 = 20 000 кредитов.
- Что есть: 39 моделей. Видео: Wan 3.0, Agnes Video 2.5, MiniMax H3. Картинки: GPT Image 2–2.6, Nano Banana 2, 2.1, Pro. Текст: GPT-6, Gemini 3.x.

| Модель | Цена |
|---|---|
| `wan-3.0` 480p / 720p / 1080p | ¥0,135 / ¥0,27 / ¥0,54 за секунду (скидка 55% до 30.12.2026) |
| `minimax-h3` 480p / 768p / 1080p | ¥0,05 / ¥0,07 / ¥0,15 за секунду |
| `agnes-video-2.5` 720p / 1080p / 2K | ¥0,10 / ¥0,17 / ¥0,23 за секунду |
| `gpt-image-2`, `gpt-image-2.5`, `gpt-image-2.6` 1K | ¥0,03 за картинку |
| `gpt-image-2.6-flare` / `-sunburst` до 4K | ¥0,13 / ¥0,14 |
| `nano-banana-2`, `nano-banana-2.1` | ¥0,06 |
| `nano-banana-pro` | ¥0,09 |
| `gpt-6.2-sol` | ¥0,90 / ¥4,50 за 1 млн |
| `gemini-3.8-flash` | ¥0,60 / ¥3,50 за 1 млн |

## SCAPI (速创) — говорящий человек, губы, видео. Wuyinkeji — тот же поставщик

- SCAPI: `https://api.scapi.net`, им пользуется автор набора. Регистрация: `https://api.scapi.net/user/register?cps=FnxNbOaE`. Wuyinkeji (`https://api.wuyinkeji.com`) это второй вход того же поставщика 速创 с тем же контрактом и похожими ценами: бери его, если SCAPI не отвечает.
- Пополнение: Alipay или WeChat Pay. Баланс только в кабинете.
- Что есть: видео Google Omni, Omni Flash 1.2, Kling Omni, Kling 4.0, Seedance 2.0 и 2.5, Grok Imagine, Vidu Q3, Wan 2.7; замена губ `video_digital_humans`; картинки Seedream 5 и 5.5, Nano Banana, GPT Image; клон голоса и озвучка.

| Модель | Цена |
|---|---|
| `video_digital_humans` (губы под свой звук) | ¥0,02 за секунду |
| `video_google_omni` (Google Omni, 720p, до 10 с) | ¥0,1 за секунду, ¥1 за 10 с |
| `video_omni_flash_1.2` (честный 1080p) | ¥0,2 за секунду |
| `video_keling_4.0`, `video_keling_4.0_flash` | ¥0,2 за секунду |
| `video_seedance2.5` (480p и 720p, 5–30 с) | ¥0,6 за секунду |
| `video_grok_imagine` | ¥0,1 за секунду |
| `video_wan2.6` (это Wan 2.7) | ¥0,3 за секунду |
| `video_omni` (Kling Omni), `video_vidu` | ¥1 за секунду |
| Seedream 5.0 Pro, Seedream 5.5 | ¥0,15 за картинку |
| `image_nanoBanana2Lite` | ¥0,08 за картинку |
| Клон голоса `POST /api/voice/clone` | ¥6 |
| Озвучка | около ¥0,0006 за символ |

## Boyesir — длинное видео до 30 секунд

- Регистрация: `https://boyesir.com/register?aff=bWK6`. Пополнение: Alipay или WeChat Pay.
- Что есть: 183 модели, почти все видео: Seedance 2.0 и 2.5 (с живыми лицами), Wan 3.0 (в том числе без цензуры), Kling 3.0 Turbo. Цены в описании каждой модели в кабинете.

| Модель | Цена |
|---|---|
| `clmm-wan-3-0-1080p-30s` | ¥6 за ролик до 30 с |
| `clmm-wan-3-0-480p-nsfw` | ¥0,43 за секунду |
| `wan3.0-video-1080p` | ¥1,03 за секунду |
| `lec-haya-seedance-2-5-m` 480p / 720p | ¥0,45 / ¥0,55 за секунду |
| `clmm-seedance-2-5-1080p-nv-30s` (живые лица) | ¥9,80 за ролик 4–30 с |
| `seedance2.0-fast-hh-720p` | ¥3,35 за ролик |

## DMXAPI — нативные резервы (дорого, проверено 11.12.2026)

- Регистрация: `https://www.dmxapi.cn/register?aff=gksZ`. Цены в юанях, видны только после входа: `https://www.dmxapi.cn/pricing`.
- По проверке 11.12.2026 все три модели нативные и настоящие (`99,8–100%`), но в разы дороже Yiciyuang/UnoRouter: `gpt-6.2-astra` ≈ ¥39,71 / ¥198,56 (`$5,96 / $29,78`), `claude-opus-5-5` ≈ ¥20 / ¥100 (`$3,00 / $15,00`), `gpt-6.2-sol` ≈ ¥10 / ¥50 (`$1,50 / $7,50`).

## Vibi — ElevenLabs и MiniMax со своим голосом

- Регистрация: `https://vibi.pro/?ref=dtjem7`, прайс `https://vibi.pro/pricing`. Оплата пакетами кредитов во вьетнамских донгах: 300 тыс. кредитов 399 000 ₫, 1 млн 899 000 ₫, 7 млн 6 999 000 ₫. При курсе около 26 000 ₫ за доллар 1000 кредитов стоят примерно $0,035–0,05; курс проверь.
- Что есть: озвучка ElevenLabs (`eleven_v4`, `eleven_multilingual_v2`) и MiniMax (`speech-2.8-hd`, свой клон голоса), смена голоса, дубляж, распознавание речи `scribe_v2`.

| Действие | Цена |
|---|---|
| Озвучка ElevenLabs | 1 кредит за символ |
| Смена голоса (STS) | около 1000 кредитов за минуту |
| Дубляж | 50 кредитов за секунду исходника |
| Распознавание `scribe_v2` | около 15 кредитов за минуту |

## ElevenLabs — официальный

- Сайт: `https://elevenlabs.io`. Оплата подпиской. Берём, когда нужен свой профессиональный клон голоса, словари произношения и таймкоды слов. Дешевле та же озвучка: Kie.ai ($0,028 за 1000 знаков) и Vibi.

## OpenRouter — только три задачи

- Сайт: `https://openrouter.ai`. Цены официальные: `GET https://openrouter.ai/api/v1/models`. Берём только распознавание речи `openai/whisper-large-v3-turbo` (запасной), эмбеддинги и бесплатную модель решений `parallel/decisions-fast`.
