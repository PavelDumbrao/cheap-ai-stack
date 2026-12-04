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

## Где дешевле Claude и GPT (04.12.2026)

Китайские шлюзы с группами дают Claude дешевле UnoRouter. Цена = официальная × множитель группы; группа выбирается при создании ключа. Сравнить живьём: `python3 scripts/prices.py claude-sonnet-5-5`.

| Модель | Yiciyuang, ¥ | XTOKEN, $ | UnoRouter, $ | APIYI, $ | PoloAPI, ¥ |
|---|---|---|---|---|---|
| `claude-haiku-5-5` | 0,11 / 0,55 | 0,018 / 0,09 (19.11) | 0,025 / 0,125 | 0,05 / 0,25 | 0,10 / 0,50 |
| `claude-sonnet-5-5` | 0,40 / 2,00 | 0,36 / 1,80 (19.11) | 0,45 / 2,24 | 1 / 5 | 2 / 10 |
| `claude-opus-5-5` | 0,76 / 3,80 | 0,72 / 3,60 (19.11) | 0,89 / 4,47 | 2 / 10 | 4 / 20 |
| `claude-fable-5-2` | 8,80 / 44 | 1,44 / 7,20 | 2,40 / 12 | 4 / 20 | 14,40 / 72 |
| `gpt-6.2-sol` | 0,36 / 1,80 | 0,12 / 0,60 | 0,046 / 0,23 | 1 / 5 | 1,60 / 8 |
| `gpt-6.2-astra` | 1,44 / 7,20 | 0,48 / 2,40 | 0,17 / 0,84 | 4 / 20 | 6,40 / 32 |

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
| `smart` | UnoRouter `claude-opus-5.5` | Yiciyuang `claude-opus-5-5` | Lingsuan `claude-opus-5-5` |
| `gpt` | UnoRouter `gpt-6.2-sol` | XTOKEN `gpt-6.2-sol` | PlusVibe `gpt-6-luna:purple` |
| `vision` | UnoRouter `gemini-4-neon` | UnoRouter `gemini-4-argon` | UnoRouter `kimi-k3.1-pro` |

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
