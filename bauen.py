"""Builds all pages from inhalt.json.  Usage: python bauen.py"""
import json, os
from html import escape as e
I = json.load(open("inhalt.json", encoding="utf-8")); A = I["adresse"]
def seite(pfad, titel, text, bild, inhalt, tiefe, extra=""):
    h = f'''<!DOCTYPE html>
<html lang="en">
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
seite("", "Projects", "Music and apps to watch and try out.", "bilder/teilen.jpg", f'<main>\n<header><h1>Projects</h1><p>Music and apps to watch and try out.</p></header>\n<ul class="projekte">\n{p}\n</ul>\n</main>\n<footer></footer>', "")
M = I["projekte"][0]
s = "\n".join(f'<li><a href="{x["ordner"]}/"><img src="{x["ordner"]}/cover.jpg" alt="" width="800" height="800"><div><h2>{e(x["titel"])}</h2><p>{e(x["zeile"])}</p></div><time>{x["dauer"]}</time></a></li>' for x in I["stuecke"])
V = [x for x in I["stuecke"] if x.get("voll")]
v = "\n".join(f'<li><a href="{x["ordner"]}/full/"><img src="{x["ordner"]}/full/vorschau.jpg" alt="" width="640" height="360"><div><h2>{e(x["titel"])}</h2><p>{e(x["zeile"])}</p></div><time>{x["voll"]["dauer"]}</time></a></li>' for x in V)
REITER = """<script>
const R = [...document.querySelectorAll('[role="tab"]')];
function zeige(t, fokus) {
  R.forEach(r => { const an = r === t; r.setAttribute("aria-selected", an); r.tabIndex = an ? 0 : -1; document.getElementById(r.getAttribute("aria-controls")).hidden = !an; });
  if (fokus) t.focus();
}
R.forEach((r, i) => {
  r.addEventListener("click", () => { zeige(r); history.replaceState(null, "", i ? "#full" : location.pathname); });
  r.addEventListener("keydown", ev => { const d = {ArrowRight: 1, ArrowLeft: -1}[ev.key]; if (d) { const n = R[(i + d + R.length) % R.length]; zeige(n, true); n.click(); } });
});
if (location.hash === "#full") zeige(R[1]);
</script>
"""
seite("music/", M["titel"], M["text"], f'music/{I["stuecke"][0]["ordner"]}/teilen.jpg', f'''<nav><a href="../">← All projects</a></nav>
<main>
<header><h1>{e(M["titel"])}</h1><p>{e(M["text"])}</p></header>
<div class="reiter" role="tablist" aria-label="Versions">
<button type="button" role="tab" id="r-shorts" aria-controls="t-shorts" aria-selected="true">Shorts <span>{len(I["stuecke"])}</span></button>
<button type="button" role="tab" id="r-full" aria-controls="t-full" aria-selected="false" tabindex="-1">Full tracks <span>{len(V)}</span></button>
</div>
<section id="t-shorts" role="tabpanel" aria-labelledby="r-shorts"><p class="erkl">About a minute each, made for the phone. Each one shows how the piece is built.</p>
<ul class="stuecke">
{s}
</ul></section>
<section id="t-full" role="tabpanel" aria-labelledby="r-full" hidden><p class="erkl">The finished songs, three to four minutes, best with headphones.</p>
<ul class="stuecke voll">
{v}
</ul></section>
</main>
<footer></footer>''', "../", REITER)
TEILEN = '''<script>
document.getElementById("teilen").addEventListener("click", async ev => {
  const b = ev.currentTarget, u = location.href.split("#")[0];
  try {
    if (navigator.share && matchMedia("(pointer:coarse)").matches) { await navigator.share({title: document.title, url: u}); return; }
    await navigator.clipboard.writeText(u); b.textContent = "Link copied";
  } catch (f) { if (f.name !== "AbortError") b.textContent = u; }
  setTimeout(() => b.textContent = "Share link", 2500);
});
</script>
'''
for x in I["stuecke"]:
    q = "".join(f'<dt>{e(a)}</dt><dd><a href="{e(l)}">{e(n)}</a></dd>' for a, n, l in x["quellen"])
    voll_hin = f'<a class="weiter" href="full/">Full track, {x["voll"]["dauer"]} →</a>' if x.get("voll") else ""
    seite(f'music/{x["ordner"]}/', f'{x["titel"]} – {M["titel"]}', x["zeile"], f'music/{x["ordner"]}/teilen.jpg', f'''<nav><a href="../">← {e(M["titel"])}</a></nav>
<main class="stueck">
<video controls playsinline preload="metadata" poster="poster.jpg" width="1080" height="1920" aria-label="Video: {e(x["titel"])}"><source src="{x["ordner"]}.mp4" type="video/mp4"></video>
<div><h1>{e(x["titel"])}</h1><p class="zeile">{e(x["zeile"])}</p><p>{e(x["text"])}</p>{voll_hin}<button id="teilen" type="button">Share link</button><dl>{q}</dl></div>
</main>
<footer></footer>''', "../../", TEILEN)

SPRUNG = """<script>
const vid = document.querySelector("video");
document.querySelectorAll("[data-t]").forEach(b => b.addEventListener("click", () => { vid.currentTime = +b.dataset.t; vid.play(); vid.scrollIntoView({behavior: "smooth", block: "nearest"}); }));
</script>
"""
def sek(t): m, s_ = t.split(":"); return int(m) * 60 + int(s_)
for x in V:
    w = x["voll"]; o = x["ordner"]
    q = "".join(f'<dt>{e(a)}</dt><dd><a href="{e(l)}">{e(n)}</a></dd>' for a, n, l in x["quellen"])
    k = ("<h2>Chapters</h2><ol class=\"kapitel\">" + "".join(f'<li><button type="button" data-t="{sek(t)}"><time>{t}</time>{e(n)}</button></li>' for t, n in w["kapitel"]) + "</ol>") if w.get("kapitel") else ""
    yt = f'<a class="weiter" href="https://youtu.be/{w["youtube"]}">Watch on YouTube →</a>' if w.get("youtube") else ""
    seite(f'music/{o}/full/', f'{x["titel"]} (full track) – {M["titel"]}', x["zeile"], f'music/{o}/teilen.jpg', f'''<nav><a href="../../#full">← {e(M["titel"])}</a></nav>
<main class="ganz">
<video controls playsinline preload="metadata" poster="vorschau.jpg" width="1920" height="1080" aria-label="Video: {e(x["titel"])}, full track"><source src="{o}-full.mp4" type="video/mp4"></video>
<div class="ganz-text"><div><p class="art">Full track · {w["dauer"]}</p><h1>{e(x["titel"])}</h1><p class="zeile">{e(x["zeile"])}</p><p>{e(w["text"])}</p>
<p class="links"><a class="weiter" href="../">Watch the Short, {x["dauer"]} →</a>{yt}</p><button id="teilen" type="button">Share link</button></div>
<div>{k}<dl>{q}</dl></div></div>
</main>
<footer></footer>''', "../../../", TEILEN + SPRUNG)
