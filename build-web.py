"""index.html-ээс өөрийн домэйн дээр тавих хувилбарыг web/ хавтаст үүсгэнэ:  python build-web.py
web/entries.json бол нийтэд харагдах судлаачийн бичлэг; байвал хэвээр үлдээнэ."""
import pathlib, re
here = pathlib.Path(__file__).parent
out = here / "web"
out.mkdir(exist_ok=True)
html = (here / "index.html").read_text(encoding="utf-8")
head = '''<meta name="description" content="Eternal Knowledge: a research database comparing education in 14 countries, in English, Japanese and Mongolian. 永遠の知：14か国の教育を比較する研究データベース。Мөнхийн эрдэм: 14 орны боловсролын судалгааны сан.">
<meta property="og:title" content="Мөнхийн эрдэм · Eternal Knowledge · 永遠の知">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%230f4a86'/%3E%3Cpath d='M16 5 27 16 16 27 5 16ZM11 11l10 10M21 11 11 21' fill='none' stroke='%23fff' stroke-width='2.4'/%3E%3C/svg%3E">'''
html, a = re.subn(r'<html lang="mn">', '<html lang="mn" data-web>', html, count=1)
html, c = re.subn(r'<meta name="claude:search"[^>]*>', lambda m: head, html, count=1)
assert a and c, "index.html-ийн толгой хэсэг өөрчлөгдсөн байна"
(out / "index.html").write_text(html, encoding="utf-8", newline="")
if not (out / "entries.json").exists():
    (out / "entries.json").write_text("[]", encoding="utf-8")
print("Бэлэн:", out)
