#!/usr/bin/env python3
"""Startskärm ("appikon-läge") för varje portad app.

En enda design för alla appar: papper, en stor ikon, spelets namn, vad det är,
tre taggar och en tydlig Spela-knapp. Kompositionen är centrerad och ryms i en
kvadrat, så samma bild fungerar som appikon, som kort i katalogen och som
förhandsvisning när man delar länken.

    python3 splash.py wordris mathmaster ...      # skriver <app>/splash/index.html
"""
from __future__ import annotations

import colorsys
import json
import pathlib
import re
import sys

from PIL import Image

PORT = pathlib.Path("/opt/data/projects/skolappar-port")
APPS = pathlib.Path("/opt/data/projects")


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def css(rgb) -> str:
    return "#%02x%02x%02x" % rgb


def accent_from_icon(slug: str, fallback: str = "#2563eb") -> str:
    """Plockar appens färg ur dess egen ikon, så startskärm och ikon matchar."""
    p = APPS / slug / "public" / "icon-512.png"
    if not p.exists():
        return fallback
    im = Image.open(p).convert("RGB").resize((64, 64))
    ranked = []
    for r, g, b in list(im.getdata()):
        h, sat, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if sat > 0.35 and v > 0.25:
            ranked.append((sat * v, (r, g, b)))
    if not ranked:
        return fallback
    ranked.sort(reverse=True)
    return css(ranked[len(ranked) // 4][1])


TEMPLATE = """<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} – {tagline}</title>
<meta name="description" content="{desc_short}">
<meta name="theme-color" content="{accent}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:title" content="{title} – {tagline}">
<meta property="og:description" content="{desc_short}">
<meta property="og:image" content="/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}/">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"{title}",
"applicationCategory":"EducationalApplication","operatingSystem":"Web",
"description":{desc_json},"inLanguage":"sv-SE","isAccessibleForFree":true,
"offers":{{"@type":"Offer","price":"0","priceCurrency":"SEK"}},
"url":"{url}/"}}
</script>
<style>
  :root {{
    --paper: #faf7f2;
    --ink: #14181f;
    --ink-soft: #4a5260;
    --accent: {accent};
    --accent-deep: {accent_deep};
    --accent-wash: {accent_wash};
  }}
  * {{ box-sizing: border-box; }}
  html, body {{ height: 100%; }}
  body {{
    margin: 0;
    background: var(--paper);
    color: var(--ink);
    font-family: Inter, "Helvetica Neue", -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
    display: grid;
    place-items: center;
    padding: max(24px, env(safe-area-inset-top)) 24px max(24px, env(safe-area-inset-bottom));
    overflow-x: hidden;
  }}
  .start {{
    width: 100%;
    max-width: 620px;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 0;
  }}
  .tile {{
    width: clamp(84px, 13vmin, 120px);
    height: clamp(84px, 13vmin, 120px);
    border-radius: 26%;
    background: var(--accent-wash);
    box-shadow: 0 10px 30px -14px rgba(20, 24, 31, .35), inset 0 0 0 1px rgba(20,24,31,.06);
    display: grid;
    place-items: center;
    overflow: hidden;
  }}
  .tile img {{ width: 100%; height: 100%; display: block; }}
  h1 {{
    margin: clamp(18px, 3.2vmin, 30px) 0 0;
    font-size: clamp(38px, 7.4vmin, 68px);
    line-height: 1.02;
    letter-spacing: -0.028em;
    font-weight: 800;
  }}
  .tag {{
    margin: clamp(8px, 1.4vmin, 14px) 0 0;
    font-size: clamp(16px, 2.35vmin, 23px);
    line-height: 1.35;
    color: var(--ink-soft);
    max-width: 34ch;
  }}
  .chips {{
    list-style: none;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 8px;
    padding: 0;
    margin: clamp(16px, 2.6vmin, 24px) 0 0;
  }}
  .chips li {{
    font-size: clamp(12px, 1.5vmin, 14px);
    font-weight: 600;
    letter-spacing: .01em;
    padding: 7px 13px;
    border-radius: 999px;
    color: var(--accent-deep);
    background: var(--accent-wash);
  }}
  .play {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    margin-top: clamp(24px, 4vmin, 38px);
    padding: clamp(15px, 2.1vmin, 20px) clamp(34px, 5.4vmin, 52px);
    border-radius: 999px;
    background: var(--accent);
    color: #fff;
    font-size: clamp(18px, 2.4vmin, 24px);
    font-weight: 700;
    letter-spacing: -0.01em;
    text-decoration: none;
    box-shadow: 0 14px 28px -14px color-mix(in srgb, var(--accent) 70%, transparent);
    transition: transform .16s ease, box-shadow .16s ease;
    -webkit-tap-highlight-color: transparent;
  }}
  .play:hover {{ transform: translateY(-1px); }}
  .play:active {{ transform: translateY(0) scale(.985); }}
  .play svg {{ width: 1em; height: 1em; }}
  .note {{
    margin: clamp(18px, 2.6vmin, 26px) 0 0;
    font-size: clamp(12px, 1.5vmin, 14px);
    color: var(--ink-soft);
    opacity: .8;
  }}
  .note a {{ color: inherit; text-decoration: none; border-bottom: 1px solid rgba(74,82,96,.3); }}
  @media (max-height: 460px) {{
    h1 {{ font-size: clamp(30px, 6vmin, 44px); }}
    .tag {{ display: none; }}
    .note {{ display: none; }}
    .play {{ margin-top: 20px; }}
  }}
</style>
</head>
<body>
  <main class="start">
    <div class="tile"><img src="/icon-512.png" alt="{title}" width="512" height="512"></div>
    <h1>{title}</h1>
    <p class="tag">{tagline}</p>
    <ul class="chips">{chips}</ul>
    <a class="play" href="./spela/">
      <svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M8 5.14v13.72a1 1 0 0 0 1.52.85l11-6.86a1 1 0 0 0 0-1.7l-11-6.86A1 1 0 0 0 8 5.14Z"/></svg>
      Spela
    </a>
    <p class="note">Gratis · ingen inloggning · <a href="https://www.skolappar.com">skolappar.com</a></p>
  </main>
</body>
</html>
"""


def build(slug: str) -> pathlib.Path:
    spec = json.loads((PORT / "specs" / f"{slug}.json").read_text())
    accent = accent_from_icon(slug)
    rgb = hex_to_rgb(accent)
    deep = mix(rgb, (20, 24, 31), 0.35)
    wash = mix(rgb, (250, 247, 242), 0.88)
    short = lambda t: re.split(r"\s+och\s+|,\s*", t)[0].strip() if t else None
    chips = "".join(
        f"<li>{c}</li>"
        for c in (spec.get("kind"), short(spec.get("learning")), spec.get("audience"))
        if c
    )
    html = TEMPLATE.format(
        title=spec["title"],
        tagline=spec["tagline"],
        desc_short=spec["description"].split(".")[0][:150],
        desc_json=json.dumps(spec["description"], ensure_ascii=False),
        url=spec.get("url", "").rstrip("/"),
        accent=accent,
        accent_deep=css(deep),
        accent_wash=css(wash),
        chips=chips,
    )
    out = APPS / slug / "splash"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    return out / "index.html"


if __name__ == "__main__":
    for s in sys.argv[1:]:
        print(build(s))