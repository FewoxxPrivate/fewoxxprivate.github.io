"""Baut alle Seiten aus inhalt.json.  Aufruf: python bauen.py"""
import json, os
from html import escape as e
I = json.load(open("inhalt.json", encoding="utf-8")); A = I["adresse"]
def seite(pfad, titel, text, bild, inhalt, tiefe, extra=""):
    h = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(text)}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0b090c">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(text)}">
<meta property="og:url" content="{A}{pfad}">
<meta property="og:image" content="{A}{bild}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{tiefe}symbol.svg" type="image/svg+xml">
<link rel="stylesheet" href="{tiefe}stil.css">
</head>
<body>
{inhalt}
{extra}</body>
</html>
'''
    if pfad: os.makedirs(pfad, exist_ok=True)
    open(os.path.join(pfad, "index.html"), "w", encoding="utf-8", newline="\n").write(h)
p = "\n".join(f'<li><a href="{e(x["link"])}"><img src="{x["bild"]}" alt="" width="800" height="800"><p class="art">{e(x["art"])}</p><h2>{e(x["titel"])}</h2><p>{e(x["text"])}</p><span class="aktion">{e(x["aktion"])}</span></a></li>' for x in I["projekte"])
seite("", "Projekte", "Musik und Apps zum Anschauen und Ausprobieren.", "bilder/teilen.jpg", f'<main>\n<header><h1>Projekte</h1><p>Musik und Apps zum Anschauen und Ausprobieren.</p></header>\n<ul class="projekte">\n{p}\n</ul>\n</main>\n<footer></footer>', "")
M = I["projekte"][0]
s = "\n".join(f'<li><a href="{x["ordner"]}/"><img src="{x["ordner"]}/cover.jpg" alt="" width="800" height="800"><div><h2>{e(x["titel"])}</h2><p>{e(x["zeile"])}</p></div><time>{x["dauer"]}</time></a></li>' for x in I["stuecke"])
seite("musik/", M["titel"], M["text"], f'musik/{I["stuecke"][0]["ordner"]}/teilen.jpg', f'<nav><a href="../">← Alle Projekte</a></nav>\n<main>\n<header><h1>{e(M["titel"])}</h1><p>{e(M["text"])}</p></header>\n<ul class="stuecke">\n{s}\n</ul>\n</main>\n<footer></footer>', "../")
TEILEN = '''<script>
document.getElementById("teilen").addEventListener("click", async ev => {
  const b = ev.currentTarget, u = location.href.split("#")[0];
  try {
    if (navigator.share && matchMedia("(pointer:coarse)").matches) { await navigator.share({title: document.title, url: u}); return; }
    await navigator.clipboard.writeText(u); b.textContent = "Link kopiert";
  } catch (f) { if (f.name !== "AbortError") b.textContent = u; }
  setTimeout(() => b.textContent = "Link teilen", 2500);
});
</script>
'''
for x in I["stuecke"]:
    q = "".join(f'<dt>{e(a)}</dt><dd><a href="{e(l)}">{e(n)}</a></dd>' for a, n, l in x["quellen"])
    seite(f'musik/{x["ordner"]}/', f'{x["titel"]} – {M["titel"]}', x["zeile"], f'musik/{x["ordner"]}/teilen.jpg', f'''<nav><a href="../">← {e(M["titel"])}</a></nav>
<main class="stueck">
<video controls playsinline preload="metadata" poster="poster.jpg" width="1080" height="1920" aria-label="Video zu {e(x["titel"])}"><source src="{x["ordner"]}.mp4" type="video/mp4"></video>
<div><h1>{e(x["titel"])}</h1><p class="zeile">{e(x["zeile"])}</p><p>{e(x["text"])}</p><button id="teilen" type="button">Link teilen</button><dl>{q}</dl></div>
</main>
<footer></footer>''', "../../", TEILEN)
