#!/usr/bin/env python3
"""Skapar Skolappar-ikoner och OG-bilder i familjens formspråk.

    python3 icon.py --out public --letter G --accent "#2563eb" \
        --title "Geogeniet" --tagline "Lär dig former med Geo" --chips "F–3,Geometri,Gratis"
"""
from __future__ import annotations

import argparse
import os
from PIL import Image, ImageDraw, ImageFont

PAPER = (250, 247, 242)
INK = (20, 24, 31)
MUTED = (91, 100, 114)
LINE = (231, 226, 217)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def hex_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def shade(rgb: tuple[int, int, int], factor: float) -> tuple[int, int, int]:
    return tuple(max(0, min(255, int(c * factor))) for c in rgb)


def gradient(size: int, accent: tuple[int, int, int]) -> Image.Image:
    img = Image.new("RGB", (size, size))
    top = shade(accent, 1.12)
    bottom = shade(accent, 0.78)
    px = img.load()
    for y in range(size):
        t = y / max(1, size - 1)
        row = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        for x in range(size):
            px[x, y] = row
    return img


def rounded_mask(size: int, radius_ratio: float) -> Image.Image:
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle(
        (0, 0, size - 1, size - 1), radius=int(size * radius_ratio), fill=255
    )
    return m


def letter_tile(size: int, letter: str, accent: tuple[int, int, int], dot: bool = True) -> Image.Image:
    base = gradient(size, accent).convert("RGBA")
    draw = ImageDraw.Draw(base)
    font = ImageFont.truetype(BOLD, int(size * 0.52))
    box = draw.textbbox((0, 0), letter, font=font)
    draw.text(
        ((size - (box[2] - box[0])) / 2 - box[0], (size - (box[3] - box[1])) / 2 - box[1] - size * 0.02),
        letter,
        font=font,
        fill=(255, 255, 255, 255),
    )
    if dot:
        r = size * 0.075
        cx, cy = size * 0.745, size * 0.255
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=PAPER + (235,))
    base.putalpha(rounded_mask(size, 0.28))
    return base


def svg_icon(letter: str, accent: str) -> str:
    light = "#%02x%02x%02x" % shade(hex_rgb(accent), 1.12)
    dark = "#%02x%02x%02x" % shade(hex_rgb(accent), 0.78)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Skolappar">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{light}"/>
      <stop offset="1" stop-color="{dark}"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="18" fill="url(#g)"/>
  <text x="32" y="43" text-anchor="middle" font-family="Inter, system-ui, sans-serif"
        font-size="34" font-weight="800" fill="#fff">{letter}</text>
  <circle cx="47.5" cy="16.5" r="4.6" fill="#faf7f2" fill-opacity="0.92"/>
</svg>
"""


def og_image(title: str, tagline: str, letter: str, accent: tuple[int, int, int], chips: list[str]) -> Image.Image:
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), PAPER)
    draw = ImageDraw.Draw(img)

    # Mjuk accentform till höger
    tint = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    td = ImageDraw.Draw(tint)
    td.ellipse((w - 520, -180, w + 260, 520), fill=accent + (26,))
    td.ellipse((w - 360, 330, w + 120, 810), fill=accent + (16,))
    img = Image.alpha_composite(img.convert("RGBA"), tint).convert("RGB")
    draw = ImageDraw.Draw(img)

    tile = letter_tile(120, letter, accent)
    img.paste(tile, (72, 64), tile)

    word = ImageFont.truetype(BOLD, 30)
    draw.text((212, 96), "skolappar", font=word, fill=MUTED)

    f_title = ImageFont.truetype(BOLD, 92 if len(title) < 14 else 76)
    draw.text((72, 232), title, font=f_title, fill=INK)

    f_tag = ImageFont.truetype(REG, 34)
    draw.text((74, 372), tagline, font=f_tag, fill=MUTED)

    f_chip = ImageFont.truetype(BOLD, 26)
    x = 74
    for chip in chips:
        tw = draw.textlength(chip, font=f_chip)
        box = (x, 470, x + tw + 56, 522)
        draw.rounded_rectangle(box, radius=26, fill=(255, 255, 255), outline=LINE, width=2)
        draw.text((x + 28, 486), chip, font=f_chip, fill=accent)
        x = box[2] + 16

    draw.line((72, 574, w - 72, 574), fill=LINE, width=2)
    draw.text((72, 588), "Gratis · ingen inloggning · fungerar på iPad", font=ImageFont.truetype(REG, 24), fill=MUTED)
    return img


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True)
    p.add_argument("--letter", required=True)
    p.add_argument("--accent", required=True)
    p.add_argument("--title", default="Skolappar")
    p.add_argument("--tagline", default="")
    p.add_argument("--chips", default="")
    a = p.parse_args()

    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    accent = hex_rgb(a.accent)
    letter = a.letter.upper()[:2]

    with open(os.path.join(out, "favicon.svg"), "w", encoding="utf-8") as fh:
        fh.write(svg_icon(letter, a.accent))

    letter_tile(512, letter, accent).save(os.path.join(out, "icon-512.png"))
    letter_tile(192, letter, accent).save(os.path.join(out, "icon-192.png"))
    letter_tile(180, letter, accent, dot=False).save(os.path.join(out, "apple-touch-icon.png"))

    # Maskable: ingen rundning, motivet inom 80 %-cirkeln
    mask = Image.new("RGBA", (512, 512), accent + (255,))
    inner = letter_tile(360, letter, accent, dot=False)
    mask.paste(inner, (76, 76), inner)
    mask.save(os.path.join(out, "icon-maskable-512.png"))

    chips = [c.strip() for c in a.chips.split(",") if c.strip()]
    og_image(a.title, a.tagline, letter, accent, chips).save(os.path.join(out, "og.png"), quality=92)
    print("ikoner + og.png skrivna till", out)


if __name__ == "__main__":
    main()