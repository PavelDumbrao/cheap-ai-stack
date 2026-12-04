#!/usr/bin/env python3
"""Живые цены UnoRouter из публичного каталога. Ключ не нужен.

    python3 scripts/uno_prices.py glm-5.3 claude-opus-5.5   # конкретные модели
    python3 scripts/uno_prices.py --find gemini             # поиск по части имени
    python3 scripts/uno_prices.py --cheapest 20             # самые дешёвые платные текстовые
    python3 scripts/uno_prices.py --free                    # бесплатные текстовые

Цены в долларах за 1 млн токенов (вход / выход) по самой дешёвой группе на эту минуту.
У моделей с фиксированной ценой (картинки, видео) показана цена за запуск.
"""
import argparse
import sys

from _common import http

CATALOG = "https://api.unorouter.com/api/pricing/catalog"


def load():
    for _ in range(2):
        code, data, err = http("GET", CATALOG, timeout=60)
        if code == 200 and data:
            d = data.get("data", data)
            return d.get("models", d) if isinstance(d, dict) else d
    sys.exit("Каталог UnoRouter недоступен: HTTP %s %s" % (code, err or ""))


def blend(m):
    """Смешанная цена: три части входа на одну часть выхода."""
    return (3 * (m.get("input_price") or 0) + (m.get("output_price") or 0)) / 4.0


def row(m):
    name = m["model_name"]
    state = "" if m.get("online", True) else "  [не в сети]"
    if m.get("is_fixed_price") or m.get("fixed_price"):
        return "%-40s $%.4f за запуск%s" % (name, m.get("fixed_price") or 0, state)
    if m.get("is_free"):
        return "%-40s бесплатно (1 запрос в минуту)%s" % (name, state)
    extra = ""
    if m.get("success_rate") is not None:
        extra = "  успешных %s%%" % m["success_rate"]
    if m.get("avg_latency_ms"):
        extra += ", %.0f с" % (m["avg_latency_ms"] / 1000.0)
    return "%-40s $%.4f / $%.4f%s%s" % (name, m.get("input_price") or 0, m.get("output_price") or 0, extra, state)


def main():
    ap = argparse.ArgumentParser(description="Живые цены UnoRouter")
    ap.add_argument("models", nargs="*", help="точные имена моделей")
    ap.add_argument("--find", help="часть имени модели")
    ap.add_argument("--cheapest", type=int, metavar="N", help="N самых дешёвых платных текстовых моделей")
    ap.add_argument("--free", action="store_true", help="бесплатные текстовые модели")
    a = ap.parse_args()
    models = load()
    by = {m["model_name"]: m for m in models}
    out = []
    for name in a.models:
        out.append(row(by[name]) if name in by else "%-40s нет в каталоге (проверь имя: --find %s)" % (name, name.split("-")[0]))
    if a.find:
        out += [row(m) for m in models if a.find.lower() in m["model_name"].lower()]
    text = [m for m in models if m.get("type", "text") == "text" and m.get("chat", True) and m.get("online", True)]
    if a.free:
        out += [row(m) for m in text if m.get("is_free")]
    if a.cheapest:
        paid = [m for m in text if not m.get("is_free") and (m.get("input_price") or 0) > 0]
        out += [row(m) for m in sorted(paid, key=blend)[: a.cheapest]]
    if not out:
        ap.print_help()
        return 0
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
