# Текстовые модели

## Как выбирать

1. Простая массовая работа (разметка, короткие ответы, черновики): бесплатные модели PlusVibe или самые дешёвые на UnoRouter.
2. Агент с инструментами: `glm-5.3` или `claude-haiku-5-5`. Сначала проверь вызов инструментов пробным запросом.
3. Сложные рассуждения, архитектура, длинный код: `claude-opus-5.5`, `gpt-6.2-astra`, `claude-fable-5.2`.
4. Нужен интернет и свежие данные: `grok-4.7`.
5. Картинки и видео на вход: `gemini-4-neon`, `kimi-k3.1-pro`.

Не бери самую дорогую модель «на всякий случай». Начни с дешёвой, поднимай уровень, когда видишь, что она не справляется.

## Цены UnoRouter, 04.12.2026

Из публичного каталога, самая дешёвая группа на момент снимка (вечер 04.12). Доллары за 1 млн токенов. Цена живёт минуты: Sonnet 5.5 в тот же день стоил и $0,12 / $0,60.

| Модель | Вход | Выход |
|---|---|---|
| `deepseek-v4-flash` | 0,009 | 0,018 |
| `gpt-6-luna` | 0,015 | 0,075 |
| `glm-5.3-flash` | 0,017 | 0,052 |
| `claude-haiku-5-5` | 0,025 | 0,125 |
| `gpt-6.2-sol` | 0,046 | 0,23 |
| `glm-5.3` | 0,063 | 0,20 |
| `grok-4.7` | 0,10 | 0,30 |
| `gpt-6.2-astra` | 0,17 | 0,84 |
| `gemini-3.8-flash` | 0,21 | 1,05 |
| `kimi-k3.1-pro` | 0,21 | 1,07 |
| `glm-5.4` | 0,36 | 1,13 |
| `claude-sonnet-5-5` | 0,45 | 2,24 |
| `gemini-4-neon` | 0,47 | 2,36 |
| `gemini-4-argon` | 0,48 | 2,40 |
| `claude-opus-5.5` | 0,89 | 4,47 |
| `claude-fable-5.2` | 2,40 | 12,00 |

Свежие числа: `python3 scripts/uno_prices.py glm-5.3 claude-opus-5.5` или `python3 scripts/uno_prices.py --cheapest 20`.

## Проверенные рабочие каналы и защита от подмен (11.12.2026)

Проверка по поведенческому отпечатку (`aimodeltester.com` 3/3), логическим тестам (`30` / `2103`), `tools`/`vision` и реальным списаниям в биллинге (`¥1 ≈ $0,15`, за 1 млн токенов, `blend 3:1 = 0,75 × вход + 0,25 × выход`):

### 1. Лучшие рабочие каналы (дёшево и по-настоящему)

| Модель | Провайдер и группа | `aimodeltester` | Реальная цена (`вход / выход` · blend 3:1) | Главные нюансы |
|---|---|---|---|---|
| `gpt-6.2-astra` | **Yiciyuang** · `GPT特价渠道` (`0,18×`) | `99,8%` | `¥1,44 / ¥7,20` = **`$0,216 / $1,080`** · `$0,432` | #1 по цене, чистый вход (`in=9`), логика/tools ✅; на мелком vision без `detail` путает лево/право |
| `gpt-6.2-astra` *(резерв GB)* | **UnoRouter** · `gpt-pro-cent-gpt-6.2-astra` (`0,056×`) | `100%` | **`$0,448 / $2,240`** · `$0,896` | Биллинг по чистому входу, логика/tools ✅; задавать `X-Group` явно |
| `gpt-6.2-sol` | **UnoRouter** · `CX-cent-2-gpt-6.2-sol` (`0,0336×`, GB) | `99,8%` | **`$0,067 / $0,336`** · `$0,134` | #1 выбор: 100% чистый вход (`in=7`), логика/tools/vision ✅ |
| `gpt-6.2-sol` *(резерв)* | **Lingsuan** · `gpt-保不降智` (`0,50×`) | `97,9%` | **`$0,150 / $0,750`** · `$0,300` | Чистый вход (`in=7`) без 5K Codex-промпта |
| `claude-opus-5-5` *(самый дешёвый)* | **Yiciyuang** · `Claude特价渠道` (`0,20×`) | `100%` | `¥0,80 / ¥4,00` = **`$0,120 / $0,600`** · `$0,240` | Требует `adaptive` thinking, логика/tools/vision ✅; при `thinking` теги `<thinking>` утекают в текст |
| `claude-opus-5-5` *(середняк)* | **Lingsuan** · `cc-aws` (`0,78×`) | `100%` | `¥3,12 / ¥15,60` = **`$0,468 / $2,340`** · `$0,936` | Логика/tools/vision ✅; **обязательно передавать свой `system`**, иначе обёртка AWS Quick называет себя «Quick» |
| `claude-opus-5-5` *(чистый топ)* | **Lingsuan** · `cc-max-企业级` (`1,88×`) | `99,9%` | `¥7,52 / ¥37,60` = **`$1,128 / $5,640`** · `$2,256` | Чистейший Anthropic `msg_011Chu...`, без обёрток и утечек |
| `claude-opus-5.5` *(резерв SG)* | **UnoRouter** · `CC-duck-claude-opus-5.5` (`0,48×`, SG) | `99,9%` | **`$1,920 / $9,600`** · `$3,840` | Чистый, работает через OpenAI-фасад |
| `MiniMax-M4` | **Lingsuan** · `国模-openai协议` (`0,30×`) | `100%` | `¥1,50 / ¥6,00` = **`$0,225 / $0,900`** · `$0,394` | Логика/tools/vision ✅, в 3,4× дешевле UnoRouter; многословный reasoning |
| `kimi-k3.1-pro` | **UnoRouter** · `a7-supplier-id-579-7427-kimi-k3.1-pro` (`0,06×`) | `85,6%` | **`$0,120 / $0,600`** · `$0,240` | Логика/tools/vision ✅; не передавать `reasoning_effort`, retry на `429` |

### 2. Настоящие, но дорогие или с сильными оговорками
- **DMXAPI (`default`):** все три модели **настоящие (`99,8–100%`)** и нативные, но дорогие — `gpt-6.2-astra` **`$5,96 / $29,78`**, `claude-opus-5-5` **`$3,00 / $15,00`** (`-ssvip` `$4,38 / $21,90`), `gpt-6.2-sol` **`$1,50 / $7,50`**.
- **Lingsuan `gpt-稳定官池 0,20×` (`$0,060/$0,300`) и `gpt-pro 0,288×` (`$0,086/$0,432`):** реальный **`gpt-6.2-sol`**, но подмешивают `4,4–5,7K` скрытых Codex-токенов (выгодны только на длинных контекстах).
- **Lconai (`default`):** `gpt-6.2-astra` (`94,5%`) и `gpt-6.2-sol` (`98,5%`) настоящие, но медленные (`10–71 с`) и дорогие (`1,5×`).
- **UnoRouter US-эталоны (`1,0×`):** `si-gpt-6.2-astra` (`$8,00 / $40,00`), `si-gpt-6.2-sol` (`$2,00 / $10,00`).

### 3. Куда точно НЕ отправлять (доказанные подмены и проблемы)
- **Lingsuan `gpt-6.2-astra` (все 6 проверенных групп `0,158×`..`1,00×`, включая `gpt-官key 1,00×`)** → там `gpt-6-luna` (`0,158×`) или `gpt-6.2-sol` (`99,8–99,9%`).
- **Lingsuan `claude-opus-5-5` в `cc-特惠 0,50×`** → `opus-4.8` / `mimo-v2.5` + утечки `<thinking>`; **`cc-max-满血 1,55×`** → `403` для стороннего API.
- **XTOKEN `Claude-Kiro 0,18×`** → подмена на `openpangu-2.0-pro/flash` (`opus-5.5 = 0%`).
- **Lconai `claude-opus-5-5-c`** → подмена на `claude-sonnet-5.5` (`100%`).
- **UnoRouter:** дешёвые CN-группы `astra`/`sol`, `claude-gg` (`0,2235×`), `glm-5.4` (`1128-5311` похож на `glm-5.3-flash/flashx`) и непиненный `auto` (улетает в `$40 / 1M`).

---

## Где дешевле Claude и GPT (сверка 11.12.2026)

Китайские шлюзы с группами дают Claude и `gpt-6.2-astra` дешевле UnoRouter. Цена = базовая цена × множитель группы; группа выбирается при создании ключа (или задаётся `X-Group` на UnoRouter). Сравнить живьём: `python3 scripts/prices.py claude-sonnet-5-5`.

| Модель | Проверенный лидер (11.12.2026) | Запасной 1 | Запасной 2 |
|---|---|---|---|
| `claude-haiku-5-5` | XTOKEN $0,018 / $0,09 | UnoRouter $0,025 / $0,125 | Lingsuan `cc-max-企业级` $0,028 / $0,141 |
| `claude-sonnet-5-5` | Yiciyuang `Claude特价渠道` ¥0,40 / ¥2,00 | UnoRouter $0,45 / $2,24 | Lingsuan |
| `claude-opus-5-5` | Yiciyuang `Claude特价渠道 0,20×` ¥0,80 / ¥4,00 (`$0,12 / $0,60`) | Lingsuan `cc-aws 0,78×` $0,468 / $2,340 | Lingsuan `cc-max-企业级 1,88×` $1,128 / $5,640 |
| `gpt-6.2-sol` | UnoRouter `CX-cent-2` $0,067 / $0,336 | Lingsuan `gpt-保不降智` $0,150 / $0,750 | DMXAPI $1,50 / $7,50 |
| `gpt-6.2-astra` | Yiciyuang `GPT特价渠道 0,18×` ¥1,44 / ¥7,20 (`$0,216 / $1,080`) | UnoRouter `gpt-pro-cent` $0,448 / $2,240 | DMXAPI $5,96 / $29,78 |

Группы и множители Lingsuan и XTOKEN, цены остальных моделей: `prices.md`.

## Цепочки по ролям

Эти же цепочки лежат в `scripts/routes.json`, по ним ходит `scripts/llm.py`.

| Роль | Основной | Запасной 1 | Запасной 2 |
|---|---|---|---|
| `free` | PlusVibe `glm-5.3-flash:free` | PlusVibe `deepseek-v4-flash-0731:free` | UnoRouter `glm-5.3-flash` |
| `fast` | UnoRouter `deepseek-v4-flash` | UnoRouter `glm-5.3-flash` | PlusVibe `glm-5.3-flash:free` |
| `default` | UnoRouter `glm-5.3` | UnoRouter `grok-4.7` | PlusVibe `minimax/minimax-m3.1-flash:cxb` |
| `research` | UnoRouter `grok-4.7` | UnoRouter `glm-5.3` | — |
| `claude-fast` | UnoRouter `claude-haiku-5-5` | Lingsuan `claude-haiku-5-5` | XTOKEN `claude-haiku-5-5` |
| `claude` | UnoRouter `claude-sonnet-5-5` | Lingsuan `claude-sonnet-5-5` | Yiciyuang `claude-opus-5-5` |
| `smart` | Yiciyuang `claude-opus-5-5` (`Claude特价渠道`) | Lingsuan `claude-opus-5-5` (`cc-aws` / `cc-max-企业级`) | UnoRouter `claude-opus-5.5` (`CC-duck`) |
| `gpt` | UnoRouter `gpt-6.2-sol` (`CX-cent-2`) | Lingsuan `gpt-6.2-sol` (`gpt-保不降智`) | Yiciyuang `gpt-6.2-astra` (`GPT特价渠道`) |
| `vision` | UnoRouter `kimi-k3.1-pro` (`579-7427`) | UnoRouter `gemini-4-neon` | UnoRouter `gemini-4-argon` |

Имена моделей у сервисов немного различаются (`claude-opus-5.5` на UnoRouter и `claude-opus-5-5` у остальных). Точное имя смотри в `GET /v1/models` нужного ключа.

## Примеры запросов

Формат OpenAI, UnoRouter:

```bash
curl -s https://api.unorouter.com/v1/chat/completions \
  -H "Authorization: Bearer $UNOROUTER_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"glm-5.3","messages":[{"role":"user","content":"Привет"}],"max_tokens":200}'
```

Конкретная группа на UnoRouter (когда дешёвая группа режет инструменты):

```bash
curl -s https://api.unorouter.com/v1/chat/completions \
  -H "Authorization: Bearer $UNOROUTER_API_KEY" -H "X-Group: <имя группы из каталога>" \
  -H "Content-Type: application/json" -d '{"model":"gpt-6.2-sol","messages":[{"role":"user","content":"Привет"}]}'
```

Нативный протокол Claude, Lingsuan:

```bash
curl -s https://lingsuan.top/v1/messages \
  -H "x-api-key: $LINGSUAN_API_KEY" -H "Authorization: Bearer $LINGSUAN_API_KEY" \
  -H "anthropic-version: 2023-06-01" -H "Content-Type: application/json" \
  -d '{"model":"claude-haiku-5-5","max_tokens":200,"messages":[{"role":"user","content":"Привет"}]}'
```

PlusVibe с вариантом и потолком цены (рубли за 1 млн токенов):

```bash
curl -s https://plusvibeapi.ru/v1/chat/completions \
  -H "Authorization: Bearer $PLUSVIBE_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"glm-5.3-flash:free","messages":[{"role":"user","content":"Привет"}],"max_price":{"input":2,"output":10}}'
```

Если цена варианта выше потолка, PlusVibe отвечает `422` и ничего не списывает.

## Подключение агента целиком

Многие агенты умеют работать через свой адрес API:

- агент с протоколом Claude (например, Claude Code): адрес `https://lingsuan.top` или `https://api.yiciyuang.com` и ключ из группы Claude. Как задать адрес и ключ, смотри в документации своего агента;
- агент с протоколом OpenAI (Codex, Cursor, Cline и похожие): адрес `https://api.unorouter.com/v1` и ключ UnoRouter.

Перед тем как переводить агента на перекупщика, проверь на коротком тесте вызов инструментов, длинный контекст и стриминг. Основную работу с личными и коммерческими данными лучше оставить на официальном доступе.

## PlusVibe: что брать

Цены в рублях за 1 млн токенов, 04.12.2026.

| Задача | Модель с вариантом | Вход / выход |
|---|---|---|
| Бесплатно | `glm-5.3-flash:free`, `deepseek-v4-flash-0731:free` | 0, общий лимит 30 млн токенов в день |
| Агенты и код дёшево | `minimax/minimax-m3.1-flash:cxb` | 1,01 / 4,01 |
| Уровень GPT дёшево | `gpt-6-luna:purple` | 0,72 / 3,56 |
| Самое дешёвое платное | `mistralai/mistral-medium-3.5:mv` | 0,23 / 1,12 |
| Claude с картинками на вход | `claude-haiku-5.5:sub5max` | 3 / 13 |
| Gemini среднего уровня | `gemini-4-hydrogen:gemini-pool` | 6,6 / 33 |
| GPT среднего уровня | `gpt-6.1-sol:purple` | 11 / 55 |

Флагманы на PlusVibe дороже, чем на UnoRouter и Yiciyuang. Берём его за бесплатные модели и оплату рублями.

## Частые поломки

- `No available channel for model … under group …`: у группы нет рабочего канала. Смени группу или сервис.
- Модель отвечает текстом вместо вызова инструмента: группа вырезает инструменты. Смени группу.
- Ответ обрывается на середине: узел режет длинный вывод. Уменьши `max_tokens` или смени вариант.
- `403` с текстом про баланс при ненулевом остатке: у некоторых сервисов есть минимальный порог. Пополни или уйди на запасной.
- Внезапно выросла цена: дешёвая группа пропала. Проверь `uno_prices.py`, при необходимости перейди на соседнюю модель.
