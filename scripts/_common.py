"""Общие функции скриптов: загрузка .env и HTTP без сторонних библиотек.

Значения ключей никогда не печатаются.
"""
import json
import os
import pathlib
import ssl
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Часть шлюзов стоит за Cloudflare и отклоняет стандартный агент Python (ошибка 1010).
USER_AGENT = "curl/8.4.0"


def load_env(path=None):
    """Читает KEY=VALUE из .env в корне репозитория. Переменные окружения важнее файла."""
    env = {}
    p = pathlib.Path(path) if path else ROOT / ".env"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            v = v.strip().strip('"').strip("'")
            if v:
                env[k.strip()] = v
    for k, v in os.environ.items():
        if v:
            env[k] = v
    return env


def http(method, url, headers=None, body=None, timeout=60):
    """Возвращает (код, данные, текст_ошибки). Код 0 означает сетевую ошибку."""
    h = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    h.update(headers or {})
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ssl.create_default_context()) as r:
            raw = r.read().decode("utf-8", "replace")
            code = r.status
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        code = e.code
    except Exception as e:  # сеть, таймаут, SSL
        return 0, None, "%s: %s" % (type(e).__name__, e)
    try:
        return code, json.loads(raw), None if code < 400 else raw[:300]
    except ValueError:
        return code, None, raw[:300]


def redact(text, env):
    """Убирает значения ключей из текста перед печатью."""
    out = str(text)
    for k, v in env.items():
        if v and len(v) >= 12 and ("KEY" in k or "TOKEN" in k or "SECRET" in k):
            out = out.replace(v, "<скрыто>")
    return out
