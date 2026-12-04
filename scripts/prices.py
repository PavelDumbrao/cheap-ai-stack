#!/usr/bin/env python3
"""Живые цены сразу по нескольким сервисам из их публичных прайсов. Ключи не нужны.

    python3 scripts/prices.py seedance            # где дешевле Seedance
    python3 scripts/prices.py claude-sonnet-5-5   # одна модель у всех сервисов
    python3 scripts/prices.py nano-banana --only kie,polo
    python3 scripts/prices.py --list              # какие прайсы умеет читать скрипт

Поиск по части имени, без учёта регистра; «-», «.», «_» и пробел считаются одним знаком.
Цены в валюте сервиса: $ — доллары, ¥ — юани (внутренний баланс китайского шлюза), ₽ — рубли.
Текстовые модели: вход / выход за 1 млн токенов. Картинки, видео, голос: за штуку,
секунду или запуск, как пишет сам сервис. У шлюзов с группами показана самая дешёвая
группа на эту минуту: её имя нужно выбрать при создании ключа в кабинете.

Lingsuan, XTOKEN, Grsai, SCAPI и Vibi отдают цены только в кабинете или на странице сайта:
их цены с датой сверки лежат в skills/cheap-ai-stack/references/prices.md.
"""
import argparse
import re
import sys

from _common import http

NEWAPI = {
    # имя: (адрес прайса, валюта, страница с ценами для человека)
    "polo": ("https://poloai.top/api/pricing", "¥", "https://poloai.top/pricing"),
    "yiciyuang": ("https://newapi.yiciyuang.com/api/pricing", "¥", "https://newapi.yiciyuang.com/pricing"),
    "iooai": ("https://console.iooai.cn/api/pricing", "¥", "https://console.iooai.cn/pricing"),
    "apiyi": ("https://api.apiyi.com/api/pricing", "$", "https://api.apiyi.com/pricing"),
}
UNO = "https://api.unorouter.com/api/pricing/catalog"
KIE = "https://api.kie.ai/client/v1/model-pricing/page"
PV_TEXT = "https://plusvibeapi.ru/api/catalog"
PV_MEDIA = "https://plusvibeapi.ru/api/media-catalog"
SOURCES = ["uno", "kie", "polo", "yiciyuang", "iooai", "apiyi", "plusvibe"]


def get(method, url, body=None):
    code, data, err = 0, None, None
    for _ in range(3):
        code, data, err = http(method, url, body=body, timeout=60)
        if code == 200 and data is not None:
            return data
    raise RuntimeError("HTTP %s %s" % (code, (err or "")[:120]))


def norm(s):
    return re.sub(r"[-._/\s]+", "-", str(s).lower())


def fmt(x):
    if x is None:
        return "?"
    if x == 0:
        return "0"
    return ("%.4f" % x).rstrip("0").rstrip(".") if x < 10 else "%.2f" % x


# ---------- источники: каждый возвращает список строк (сервис, модель, цена, сортировка, группа) ----------

def src_uno():
    d = get("GET", UNO)
    d = d.get("data", d)
    models = d.get("models", d) if isinstance(d, dict) else d
    out = []
    for m in models:
        if not m.get("online", True):
            continue
        name = m["model_name"]
        if m.get("is_fixed_price") or m.get("fixed_price"):
            p = m.get("fixed_price") or 0
            out.append(("uno", name, "$%s за запуск" % fmt(p), p, ""))
        elif m.get("is_free"):
            out.append(("uno", name, "бесплатно, 1 запрос в минуту", 0, ""))
        else:
            i, o = m.get("input_price") or 0, m.get("output_price") or 0
            out.append(("uno", name, "$%s / $%s за 1M" % (fmt(i), fmt(o)), (3 * i + o) / 4, ""))
    return out


def src_kie():
    out, page = [], 1
    while page < 30:
        d = get("POST", KIE, {"pageNum": page, "pageSize": 100}).get("data") or {}
        recs = d.get("records") or []
        for r in recs:
            try:
                p = float(r.get("usdPrice") or 0)
            except ValueError:
                p = 0
            out.append(("kie", r["modelDescription"], "$%s %s" % (r.get("usdPrice"), r.get("creditUnit", "")), p, ""))
        if len(recs) < 100:
            break
        page += 1
    return out


def newapi_price(m, ratios, usable):
    """Цена модели в самой дешёвой доступной группе шлюза на движке New API."""
    groups = [g for g in (m.get("enable_groups") or []) if g in ratios and (not usable or g in usable)]
    if not groups:
        return None
    g = min(groups, key=lambda x: ratios[x])
    r = ratios[g]
    if m.get("quota_type") == 1:  # за запуск
        p = (m.get("model_price") or 0) * r
        return "%s за запуск", (p,), p, g
    expr = m.get("billing_expr") or ""
    pm, cm = re.search(r"\bp\s*\*\s*([\d.]+)", expr), re.search(r"\bc\s*\*\s*([\d.]+)", expr)
    if pm:
        i = float(pm.group(1)) * r
        o = float(cm.group(1)) * r if cm else 0
    else:
        i = (m.get("model_ratio") or 0) * 2 * r
        o = i * (m.get("completion_ratio") or 1)
    return "%s / %s за 1M", (i, o), (3 * i + o) / 4, g


def src_newapi(name):
    url, cur, _ = NEWAPI[name]
    d = get("GET", url)
    ratios = d.get("group_ratio") or {}
    usable = set((d.get("usable_group") or {}).keys())
    out = []
    for m in d.get("data") or []:
        res = newapi_price(m, ratios, usable)
        if not res:
            continue
        tpl, vals, sort, g = res
        out.append((name, m["model_name"], tpl % tuple(cur + fmt(v) for v in vals), sort, g))
    return out


def src_plusvibe():
    out = []
    for m in get("GET", PV_TEXT):
        best = None
        for v in m.get("variants") or []:
            i, o = v.get("inputRub"), v.get("outputRub")
            if i is None or o is None:
                continue
            s = (3 * i + o) / 4
            if best is None or s < best[0]:
                best = (s, i, o, v.get("pinAs") or v.get("addressAs") or "")
        if best:
            out.append(("plusvibe", m.get("apiModel") or m["model"], "₽%s / ₽%s за 1M" % (fmt(best[1]), fmt(best[2])), best[0], best[3]))
    media = get("GET", PV_MEDIA)
    for m in media.get("models", []) if isinstance(media, dict) else media:
        if m.get("fromRub") is None:
            continue
        note = " (сейчас недоступна)" if "недоступн" in (m.get("note") or "") else ""
        out.append(("plusvibe", m["model"], "от ₽%s %s%s" % (fmt(m["fromRub"]), m.get("unit", ""), note), m["fromRub"], ""))
    return out


def load(name):
    if name == "uno":
        return src_uno()
    if name == "kie":
        return src_kie()
    if name == "plusvibe":
        return src_plusvibe()
    return src_newapi(name)


def main():
    ap = argparse.ArgumentParser(description="Живые цены по нескольким сервисам")
    ap.add_argument("query", nargs="?", help="часть имени модели, например seedance или claude-sonnet")
    ap.add_argument("--only", help="через запятую: " + ",".join(SOURCES))
    ap.add_argument("--top", type=int, default=8, help="сколько самых дешёвых строк на сервис (по умолчанию 8)")
    ap.add_argument("--list", action="store_true", help="показать, какие прайсы читает скрипт")
    a = ap.parse_args()
    if a.list:
        print("uno        UnoRouter, $      " + UNO)
        print("kie        Kie.ai, $         " + KIE + " (POST)")
        for k, (u, c, _) in NEWAPI.items():
            print("%-10s %-17s %s" % (k, k + ", " + c, u))
        print("plusvibe   PlusVibe, ₽       " + PV_TEXT + " и " + PV_MEDIA)
        return 0
    if not a.query:
        ap.print_help()
        return 0
    names = [s.strip() for s in (a.only or ",".join(SOURCES)).split(",") if s.strip()]
    q = norm(a.query)
    failed = []
    found = False
    for n in names:
        if n not in SOURCES:
            failed.append("%s: нет такого прайса (см. --list)" % n)
            continue
        try:
            rows = [r for r in load(n) if q in norm(r[1])]
        except Exception as e:  # сеть или сервис поменял формат
            failed.append("%s: %s" % (n, e))
            continue
        if not rows:
            continue
        found = True
        rows.sort(key=lambda r: r[3])
        print("== %s (%d совпадений, показаны %d самых дешёвых)" % (n, len(rows), min(len(rows), a.top)))
        for r in rows[: a.top]:
            grp = "   выбрать: %s" % r[4] if r[4] else ""
            print("  %-46s %s%s" % (r[1][:46], r[2], grp))
    if not found and not failed:
        print("Ничего не нашлось по «%s». Попробуй короче: seedance, sonnet, nano-banana." % a.query)
    for f in failed:
        print("!! " + f, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
