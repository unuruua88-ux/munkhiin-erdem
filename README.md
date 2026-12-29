# Мөнхийн эрдэм · Eternal Knowledge · 永遠の知

14 орны боловсролын системийг 12 хэсгээр харьцуулж, Монголд нутагшуулах боломжийг эрэх докторын судалгааны мэдээллийн сан.

A doctoral research database that compares the education systems of 14 countries across 12 areas and looks for what could be adapted to Mongolia. Available in Mongolian, English and Japanese.

**Сайт / Live site:** https://erdem.unurjargal.it.com

## Файлууд

| Файл | Үүрэг |
|---|---|
| `index.html` | Сайтын эх код: HTML, CSS, JavaScript |
| `build-web.py` | Нийтийн сайтын хувилбарыг `web/` хавтаст үүсгэнэ |
| `web/index.html` | Нийтийн сайтын бэлэн хувилбар. Гараар засахгүй |
| `web/entries.json` | Нийтэд гаргасан судалгааны бичлэгүүд |

## Ажиллуулах

```
python build-web.py
python -m http.server 8000 --directory web
```

Дараа нь http://localhost:8000 хаягийг нээнэ.
