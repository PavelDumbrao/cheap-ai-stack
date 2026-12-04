#!/usr/bin/env python3
"""Проверка ключей из .env бесплатными запросами. Ключи не печатаются.

    python3 scripts/check_keys.py            # все сервисы
    python3 scripts/check_keys.py UNOROUTER  # только те, в имени которых есть слово
"""
import sys

from _common import http, load_env, redact

BEARER, RAW, XI = "bearer", "raw", "xi"

# (переменная, сервис, стиль заголовка, адрес бесплатной проверки или None)
SERVICES = [
    ("UNOROUTER_API_KEY", "UnoRouter", BEARER, "https://api.unorouter.com/v1/models"),
    ("LINGSUAN_API_KEY", "Lingsuan", BEARER, "https://lingsuan.top/v1/models"),
    ("YICIYUANG_API_KEY", "Yiciyuang (текст)", BEARER, "https://api.yiciyuang.com/v1/models"),
    ("YICIYUANG_MEDIA_KEY", "Yiciyuang (видео)", BEARER, "https://api.yiciyuang.com/v1/models"),
    ("XTOKEN_API_KEY", "XTOKEN", BEARER, "https://api.xtokenmirror.com/v1/models"),
    ("PLUSVIBE_API_KEY", "PlusVibe", BEARER, "https://plusvibeapi.ru/v1/models"),
    ("OPENROUTER_API_KEY", "OpenRouter", BEARER, "https://openrouter.ai/api/v1/key"),
    ("VIBI_API_KEY", "Vibi", XI, "https://api.vibi.pro/v1/auth/me"),
    ("ELEVENLABS_API_KEY", "ElevenLabs", XI, "https://api.elevenlabs.io/v1/user"),
    ("DMXAPI_API_KEY", "DMXAPI", BEARER, "https://www.dmxapi.cn/v1/models"),
    ("IOOAI_API_KEY", "IOOAI", BEARER, "https://api.iooai.cn/v1/models"),
    ("SCAPI_KEY", "SCAPI", RAW, None),
    ("POLOAI_API_KEY", "PoloAPI", BEARER, None),  # ключ привязан к группе, общие адреса отвечают 403
    ("WUYINKEJI_API_KEY", "Wuyinkeji", RAW, None),
    ("BOYESIR_API_KEY", "Boyesir", BEARER, None),
    ("GRSAI_API_KEY", "Grsai", BEARER, None),
    ("SEED2_API_KEY", "seed2.io", BEARER, None),
    ("APIYI_API_KEY", "APIYI", BEARER, None),
    ("KIE_API_KEY", "Kie.ai", BEARER, None),
    ("WAVESPEED_API_KEY", "WaveSpeed", BEARER, None),
]


def auth_headers(style, key):
    if style == XI:
        return {"xi-api-key": key}
    if style == RAW:
        return {"Authorization": key}
    return {"Authorization": "Bearer " + key}


def describe(name, data):
    """Короткая безопасная сводка ответа: число моделей или остаток, без личных данных."""
    if not isinstance(data, dict):
        return ""
    if isinstance(data.get("data"), list):
        return "моделей: %d" % len(data["data"])
    if name == "Vibi" and "credit_balance" in data:
        return "кредитов: %s" % data["credit_balance"]
    if name == "OpenRouter" and isinstance(data.get("data"), dict):
        d = data["data"]
        return "потрачено $%s, лимит %s" % (d.get("usage"), d.get("limit"))
    return ""


def main():
    env = load_env()
    only = [a.upper() for a in sys.argv[1:]]
    ok = bad = empty = 0
    for var, name, style, url in SERVICES:
        if only and not any(o in var for o in only):
            continue
        key = env.get(var)
        if not key:
            empty += 1
            print("—  %-22s %-20s ключа нет" % (var, name))
            continue
        if url is None:
            print("?  %-22s %-20s ключ задан; бесплатной проверки нет, подтвердит первый платный запуск" % (var, name))
            continue
        code, data, err = http("GET", url, auth_headers(style, key), timeout=30)
        if code == 0:  # обрыв связи: одна повторная попытка
            code, data, err = http("GET", url, auth_headers(style, key), timeout=30)
        if code == 200 and not (isinstance(data, dict) and data.get("success") is False):
            ok += 1
            print("OK %-22s %-20s работает %s" % (var, name, describe(name, data)))
        else:
            bad += 1
            hint = {401: "ключ не принят", 403: "нет доступа: ключ, группа или баланс", 429: "лимит запросов",
                    0: "нет связи с сервисом"}.get(code, "ошибка")
            print("!! %-22s %-20s HTTP %s, %s. %s" % (var, name, code, hint, redact(err or "", env)[:160]))
    print("\nИтог: работает %d, с ошибкой %d, без ключа %d." % (ok, bad, empty))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
