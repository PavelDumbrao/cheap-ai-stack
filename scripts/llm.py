#!/usr/bin/env python3
"""Запрос к текстовой модели с автоматическим запасным маршрутом.

    python3 scripts/llm.py --role fast "Ответь одним словом: работает?"
    python3 scripts/llm.py --role smart --system "Ты редактор" "Сократи текст: ..."
    python3 scripts/llm.py --role fast --skip 1 "..."     # пропустить первый шаг цепочки (проверка запасного)
    python3 scripts/llm.py --model uno:glm-5.3 "..."      # один конкретный маршрут
    echo "длинный текст" | python3 scripts/llm.py --role default -

Цепочки лежат в scripts/routes.json. Скрипт идёт по цепочке слева направо и берёт первый
сервис, который ответил. Ответ модели печатается в stdout, ход по цепочке в stderr.
Ключи читаются из .env в корне репозитория и не печатаются.
"""
import argparse
import json
import pathlib
import sys
import time

from _common import http, load_env, redact

ROUTES = pathlib.Path(__file__).resolve().parent / "routes.json"


def log(msg):
    print(msg, file=sys.stderr)


def ask(provider, model, messages, env, max_tokens, temperature, timeout):
    """Возвращает (текст, usage) или бросает RuntimeError с причиной."""
    key = env.get(provider["env"])
    if not key:
        raise RuntimeError("нет ключа %s" % provider["env"])
    body = {"model": model, "messages": messages, "max_tokens": max_tokens}
    if temperature is not None:
        body["temperature"] = temperature
    if not model.endswith(":free"):
        body.update(provider.get("extra_body") or {})
    headers = {"Authorization": "Bearer " + key}
    headers.update(provider.get("headers") or {})
    url = provider["base"].rstrip("/") + "/chat/completions"
    code, data, err = http("POST", url, headers, body, timeout)
    if code == 0:  # обрыв связи до ответа: одна повторная попытка
        time.sleep(2)
        code, data, err = http("POST", url, headers, body, timeout)
    if code != 200 or not isinstance(data, dict):
        raise RuntimeError("HTTP %s %s" % (code, redact(err or "", env)[:200]))
    if data.get("error"):
        raise RuntimeError("ошибка сервиса: %s" % redact(json.dumps(data["error"], ensure_ascii=False), env)[:200])
    try:
        msg = data["choices"][0]["message"]
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("непонятный ответ сервиса")
    text = (msg.get("content") or "").strip() if isinstance(msg.get("content"), str) else ""
    if not text:
        raise RuntimeError("пустой ответ модели (у рассуждающих моделей увеличь --max-tokens)")
    return text, data.get("usage") or {}


def main():
    ap = argparse.ArgumentParser(description="Запрос к текстовой модели с запасным маршрутом")
    ap.add_argument("prompt", help="текст запроса или '-' для чтения из stdin")
    ap.add_argument("--role", default="default", help="роль из routes.json (по умолчанию default)")
    ap.add_argument("--model", help="один маршрут вида сервис:модель, без цепочки")
    ap.add_argument("--system", help="системная инструкция")
    ap.add_argument("--skip", type=int, default=0, help="пропустить первые N шагов цепочки")
    ap.add_argument("--max-tokens", type=int, default=1500)
    ap.add_argument("--temperature", type=float)
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--json", action="store_true", help="напечатать результат как JSON с маршрутом и usage")
    a = ap.parse_args()

    cfg = json.loads(ROUTES.read_text(encoding="utf-8"))
    env = load_env()
    prompt = sys.stdin.read() if a.prompt == "-" else a.prompt
    messages = ([{"role": "system", "content": a.system}] if a.system else []) + [{"role": "user", "content": prompt}]

    if a.model:
        if ":" not in a.model:
            sys.exit("--model задаётся как сервис:модель, например uno:glm-5.3")
        name, model = a.model.split(":", 1)
        chain = [[name, model]]
    else:
        if a.role not in cfg["roles"]:
            sys.exit("Нет роли %r. Есть: %s" % (a.role, ", ".join(cfg["roles"])))
        chain = cfg["roles"][a.role][a.skip:]
    if not chain:
        sys.exit("Цепочка пуста: проверь --skip и routes.json")

    reasons = []
    for step, (name, model) in enumerate(chain, 1):
        provider = cfg["providers"].get(name)
        if not provider:
            reasons.append("%s: сервис не описан в routes.json" % name)
            continue
        t0 = time.time()
        try:
            text, usage = ask(provider, model, messages, env, a.max_tokens, a.temperature, a.timeout)
        except RuntimeError as e:
            reasons.append("%s %s: %s" % (name, model, e))
            log("[%d/%d] %s %s не ответил: %s" % (step, len(chain), name, model, e))
            continue
        sec = time.time() - t0
        if reasons:
            log("Основной маршрут не сработал, ответил запасной.")
        log("[%d/%d] ответил %s %s за %.1f с, токены: вход %s, выход %s" % (
            step, len(chain), name, model, sec, usage.get("prompt_tokens", "?"), usage.get("completion_tokens", "?")))
        if a.json:
            print(json.dumps({"provider": name, "model": model, "seconds": round(sec, 1), "usage": usage,
                              "skipped": reasons, "text": text}, ensure_ascii=False, indent=2))
        else:
            print(text)
        return 0
    log("Ни один маршрут не ответил:\n- " + "\n- ".join(reasons))
    log("Что делать: проверь ключи (python3 scripts/check_keys.py), баланс в кабинетах и имена моделей в routes.json.")
    return 2


if __name__ == "__main__":
    sys.exit(main())
