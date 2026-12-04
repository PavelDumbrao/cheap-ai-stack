# Картинки

## Что брать

| Задача | Сервис и модель | Цена | Проверено |
|---|---|---|---|
| Самая дешёвая картинка | Wuyinkeji `image_nanoBanana2Lite` | ¥0,08 за штуку (≈1 ₽), 1024×1024 за ~16 с | 09.07.2026 |
| Дешёвый Flux | UnoRouter `flux.2-klein-4b`, `flux.2-klein-9b` | $0,003 и $0,0085 | цена 04.12.2026 |
| Nano Banana 2.1: реалистичные люди, правки по фото, русский текст | UnoRouter `gemini-nano-banana-2.1` | $0,024 | цена 04.12.2026 |
| То же, запасной | Grsai `nano-banana-2.1`; PlusVibe `nano-banana-2:white` | цена в кабинете; 1,89 / 2,51 / 3,14 ₽ за 1K / 2K / 4K | 04.12.2026 |
| Nano Banana Pro | PlusVibe `nano-banana-pro:white` | 4,06 / 4,06 / 5,42 ₽ за 1K / 2K / 4K | 04.12.2026 |
| GPT Image: плакаты, надписи | UnoRouter `gpt-image-2.5` | $0,037 | цена 04.12.2026 |
| То же, запасной | PlusVibe `gpt-image-2:yellow`; Wuyinkeji GPT-Image-2; Grsai `gpt-image-2.6` | от 0,73 ₽; ¥0,1; цена в кабинете | 04.12.2026 |
| Seedream, Recraft, Flux 3 | PlusVibe `seedream-5-5:pixel`, `recraft-v4-1:flow`, `flux-3-klein:pixel` | 2,44 ₽; 0,95 ₽; от 1,09 ₽ | 04.12.2026 |
| Бесплатные черновики | UnoRouter `agnes-image-2.5-flash:free` | 0 | есть в каталоге, качество проверяй сам |
| Midjourney, Flux Kontext, апскейл, удаление фона | Kie.ai | в кредитах | — |

## Порядок запасных

1. Nano Banana: UnoRouter → PlusVibe → Grsai → Wuyinkeji (семейство NanoBanana, ¥0,08–0,3) → Kie.ai.
2. GPT Image: UnoRouter → PlusVibe → Wuyinkeji → Grsai → Lingsuan (группа для GPT Image).
3. Flux и остальное: UnoRouter → PlusVibe → Kie.ai.

## Примеры

Wuyinkeji, отправка и опрос (ключ без слова Bearer):

```bash
curl -sS -X POST "https://api.wuyinkeji.com/api/async/image_nanoBanana2Lite" \
  -H "Authorization: $WUYINKEJI_API_KEY" -H "Content-Type: application/json" \
  -d '{"prompt":"Рыжий кот в очках читает книгу, мягкий свет"}'
# → {"code":200,"data":{"id":"image_<uuid>","count":"1"}}

curl -sS "https://api.wuyinkeji.com/api/async/detail?id=image_<uuid>" -H "Authorization: $WUYINKEJI_API_KEY"
# data.status: 2 = готово, ссылки в data.result; 3 = ошибка, причина в data.message
```

PlusVibe, единый медиа-адрес:

```bash
curl -s https://plusvibeapi.ru/api/media/generate \
  -H "Authorization: Bearer $PLUSVIBE_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"nano-banana-2:white","prompt":"Рыжий кот в очках читает книгу","opts":{}}'
# → 202, jobId и priceRub. Дальше GET /api/media/jobs/{jobId} до "status":"success", ссылки в resultUrls
```

Точные параметры (`opts`) и цены по разрешениям: `GET https://plusvibeapi.ru/api/media/price-table?model=nano-banana-2:white`.

UnoRouter: параметры картинок у моделей разные. Возьми точный формат запроса из описания модели в каталоге (`GET /api/pricing/catalog`, поле с параметрами) или из документации `https://unorouter.com/en/docs/platform`, сделай один пробный запуск и запомни рабочее тело запроса.

## Правила

- Картинку с лицом человека для дальнейшего видео делай резкой, с ровным светом, лицо целиком в кадре.
- Референсы передавай публичными ссылками или сжатыми до ~300 КБ. Большие файлы в теле запроса подвешивают отправку.
- Готовые файлы скачивай сразу: ссылки у перекупщиков живут недолго.
- Перед серией из десятков картинок сделай одну пробную и покажи человеку.
