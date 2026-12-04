# Дешёвый ИИ-стек

Где брать текстовые модели, картинки, видео, голос, распознавание речи, эмбеддинги и «решения» в разы дешевле официальных цен. Это рабочий список сервисов, которыми мы сами пользуемся каждый день, а не обзор рынка.

Репозиторий сделан для ИИ-агента (Claude Code, Codex, Antigravity, Cursor и любого другого). Вы даёте агенту ссылку, он читает инструкцию и ведёт вас по шагам: спрашивает, что вам нужно, говорит, где зарегистрироваться и какой ключ взять, сам проверяет ключ и дальше работает через самый дешёвый рабочий маршрут с запасными вариантами.

## Как начать

Скопируйте агенту этот текст:

```text
Склонируй https://github.com/PavelDumbrao/cheap-ai-stack, прочитай AGENTS.md и выполни всё, что там написано. Веди меня по шагам.
```

Дальше отвечайте на вопросы агента. Ключи вставляйте в файл `.env`, который агент создаст сам. В чат ключи не пишите.

## Что внутри

| Что нужно | Основной сервис | Запасной |
|---|---|---|
| Текстовые модели (GPT, Claude, Gemini, GLM, DeepSeek, Grok, Kimi) | UnoRouter | Lingsuan, Yiciyuang, XTOKEN, PlusVibe |
| Бесплатные текстовые модели | PlusVibe (30 млн токенов в день), UnoRouter `:free` | — |
| Оплата рублями, картой или через СБП | PlusVibe | — |
| Картинки | Kie.ai, UnoRouter, Yiciyuang | Grsai, SCAPI, PoloAPI, APIYI, PlusVibe |
| Видео: говорящий человек по фото | Yiciyuang, SCAPI, Boyesir | Grsai, Kie.ai, PlusVibe |
| Видео: сцены и перебивки (Seedance, Wan, Kling, Veo, Omni, Grok) | Kie.ai, SCAPI, Yiciyuang, IOOAI | PoloAPI, Grsai, Boyesir, seed2.io, APIYI, DMXAPI, PlusVibe |
| Замена губ под готовый голос | SCAPI | Kie.ai (InfiniteTalk, Kling AI Avatar) |
| Озвучка и клон голоса | Kie.ai (ElevenLabs из библиотеки), Vibi (свой клон голоса) | официальный ElevenLabs |
| Музыка | Kie.ai (Suno) | — |
| Распознавание речи | Vibi `scribe_v2` | OpenRouter Whisper, UnoRouter `:free`, PlusVibe |
| Эмбеддинги | UnoRouter, OpenRouter | PlusVibe |
| Быстрые решения «да/нет», классификация | OpenRouter `parallel/decisions-fast` (бесплатно) | PlusVibe `/v1/decisions` |
| Проверка готового видео моделью | UnoRouter, Gemini 4 Neon | Gemini 4 Argon |

Порядок запасных вариантов: [skills/cheap-ai-stack/SKILL.md](skills/cheap-ai-stack/SKILL.md). Что есть у каждого сервиса и сколько стоит, шпаргалка «где дешевле всего»: [references/prices.md](skills/cheap-ai-stack/references/prices.md). Карточки сервисов (адрес, авторизация, особенности): [references/services.md](skills/cheap-ai-stack/references/services.md).

Живые цены сразу у семи сервисов, без ключей:

```bash
python3 scripts/prices.py claude-sonnet-5-5
python3 scripts/prices.py seedance
```

## Все сервисы набора

| Сервис | Что даёт | Валюта | Регистрация |
|---|---|---|---|
| UnoRouter | 289 моделей одним ключом: текст, картинки, эмбеддинги, 149 бесплатных | $ | [ссылка](https://unorouter.com/register?aff=RjPc) |
| Yiciyuang | самый дешёвый Claude, GPT, видео Seedance 2.5, Omni, Wan 3.0, картинки | ¥ | [ссылка](https://api.yiciyuang.com/register?aff=W3q1) |
| XTOKEN | дешёвый Claude Fable и Haiku, GPT, Gemini | $ | [ссылка](https://www.xtokenmirror.com/register?aff=ZG5QGBUS7EBB) |
| Lingsuan | Claude и GPT с родным протоколом, картинки GPT Image | ¥ (кредиты) | [ссылка](https://lingsuan.top/register?aff=3A6YJFN6WK6M) |
| PlusVibe | оплата рублями, бесплатные модели, картинки, видео, распознавание речи | ₽ | [ссылка](https://plusvibeapi.ru/?ref=68E5PL9X) |
| APIYI | запасной шлюз: Claude, GPT, картинки, Seedance 2.0 | $ | `https://api.apiyi.com` |
| PoloAPI | Veo 3.1, Grok Video, Omni Flash, картинки, текст | ¥ | `https://poloai.top` |
| IOOAI | дешёвый Seedance 2.5 и Wan 3.0 | ¥ | [ссылка](https://console.iooai.cn/register?aff=7rGC) |
| Kie.ai | самый большой каталог медиа: видео, губы, картинки, ElevenLabs, Suno | $ | `https://kie.ai` |
| Grsai | Wan 3.0, Agnes Video, GPT Image, Nano Banana | ¥ | `https://grsai.ai` |
| SCAPI (вход 2: Wuyinkeji) | губы под свой голос, говорящий человек по фото, Omni, Kling, Seedance | ¥ | `https://api.scapi.net` |
| Boyesir | длинное видео до 30 с: Wan 3.0, Seedance 2.5 | ¥ | [ссылка](https://boyesir.com/register?aff=bWK6) |
| DMXAPI | запасной Seedance 2.0 | ¥ | [ссылка](https://www.dmxapi.cn/register?aff=gksZ) |
| seed2.io | Seedance 2.0 с референсами | $ | `https://seed2.io` |
| Vibi | ElevenLabs и MiniMax со своим голосом, распознавание речи | ₫ (кредиты) | `https://vibi.pro` |
| ElevenLabs | официальный голос лучшего качества | $ | `https://elevenlabs.io` |
| OpenRouter | только Whisper, эмбеддинги, бесплатные решения «да/нет» | $ | `https://openrouter.ai` |

Ссылки «ссылка» реферальные: цена для вас та же, автору сервис начисляет бонус.

## Примеры цен

Снимок на 04.12.2026. Цены у перекупщиков меняются каждый день, агент обязан сверять их перед работой.

- Claude Opus 5.5: ¥0,76 за 1 млн входных токенов (Yiciyuang), $0,72 (XTOKEN), $0,89 (UnoRouter).
- Claude Sonnet 5.5: ¥0,40 за 1 млн входных токенов (Yiciyuang), $0,36 (XTOKEN).
- Claude Haiku 5.5: $0,018 за 1 млн входных токенов (XTOKEN), $0,025 (UnoRouter).
- DeepSeek V4 Flash: $0,009 за 1 млн входных токенов (UnoRouter).
- GLM 5.3 Flash и DeepSeek V4 Flash: бесплатно на PlusVibe, до 30 млн токенов в день на аккаунт.
- Говорящий человек 10 секунд, 720p, русская речь: около 9 ₽ (Yiciyuang `omni-fast-no-water`).
- Говорящий ролик до 30 секунд в 1080p: около 72 ₽ (Wan 3.0 на Boyesir).
- Картинка Nano Banana 2.1: $0,02 (Kie.ai), $0,024 (UnoRouter); Nano Banana 2 Lite около 1 ₽ (SCAPI). Самая дешёвая картинка: $0,004 (Kie.ai `z-image`).
- Seedance 2.5, 480p: от ¥0,23 за секунду (IOOAI), ¥0,26 (Yiciyuang). Wan 3.0, 480p: $0,04 за секунду (Kie.ai).
- Замена губ под свой голос: ¥0,02 за секунду (SCAPI), $0,015 (Kie.ai InfiniteTalk, 480p).
- Распознавание часа записи: около 3 ₽ (Vibi `scribe_v2`).

## Честно о рисках

- Почти все сервисы здесь, кроме OpenRouter, ElevenLabs и Kie.ai, это неофициальные перепродавцы доступа. Сервис может поднять цену, отключить модель или закрыться.
- Не кладите на счёт больше, чем готовы потерять. Начинайте с минимального пополнения.
- Не отправляйте через перекупщиков пароли, ключи, паспортные данные и чужие персональные данные. Считайте, что ваш запрос видит посредник.
- Одна и та же модель у разных перекупщиков может отвечать по-разному: урезанный контекст, отключённые инструменты, другая модель под тем же именем. Поэтому в скилле есть проверка после подключения.
- Всегда держите запасной маршрут. Весь скилл построен вокруг этого.

## Структура

```text
AGENTS.md                  инструкция для агента: как вести человека по шагам
PROMPT.md                  текст, который человек даёт агенту
.env.example               имена переменных для ключей, без значений
skills/cheap-ai-stack/     сам скилл и справочники
scripts/check_keys.py      проверка ключей без трат
scripts/prices.py          живые цены сразу у семи сервисов, без ключей
scripts/uno_prices.py      живые цены UnoRouter
scripts/llm.py             запрос к текстовой модели с автоматическим запасным маршрутом
scripts/routes.json        цепочки «основной → запасной» по ролям
```

## Вопросы и правки

Нашли сервис дешевле, модель пропала или изменился адрес: откройте Issue или Pull Request. В описании укажите дату проверки и что именно вы запускали.

Лицензия MIT. Автор не работает в перечисленных сервисах и не отвечает за их работу. Часть ссылок на регистрацию реферальные: цена для вас та же, автору сервис начисляет бонус.
