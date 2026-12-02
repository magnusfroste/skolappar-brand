#!/usr/bin/env python3
"""Lägger Skolappar-ikoner + theme-color i alla appar och committar på port/self-hosted."""
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ICON = os.path.join(HERE, "icon.py")

APPS = {
    "geogeniet": dict(
        path="/opt/data/cache/scratch/geogeniet", letter="G", accent="#2563eb",
        title="Geogeniet", tagline="Lär dig former med Geo", chips="F–3,Geometri,Gratis"),
    "brickpussel": dict(
        path="/opt/data/projects/brickpussel", letter="P", accent="#f0a500",
        title="Brickpussel", tagline="Det klassiska skjutpusslet", chips="4–9,Logik,Gratis"),
    "mathmaster": dict(
        path="/opt/data/projects/mathmaster", letter="M", accent="#2563eb",
        title="MatteMästaren", tagline="Träna multiplikation med dra-och-släpp", chips="2–6,Matematik,Gratis"),
    "multiply-magic": dict(
        path="/opt/data/projects/multiply-magic", letter="×", accent="#2563eb",
        title="MultiplyMagic", tagline="Gångertabellen som spel", chips="3–7,Matematik,Gratis"),
    "wordris": dict(
        path="/opt/data/projects/wordris", letter="W", accent="#d6367f",
        title="Wordris", tagline="Ordspel för nybörjarläsare", chips="1–6,Svenska,Gratis"),
    "codeadventure": dict(
        path="/opt/data/projects/codeadventure", letter="K", accent="#7c3aed",
        title="Kodäventyret", tagline="Blockprogrammering för de yngsta", chips="F–6,Kod,Gratis"),
    "glosboken": dict(
        path="/opt/data/projects/glosboken", letter="B", accent="#0e9488",
        title="Glosboken", tagline="Glosor och begrepp med repetition", chips="4–Gymnasiet,Språk,Gratis"),
}


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, timeout=600)


def main():
    only = os.environ.get("ONLY", "").split(",") if os.environ.get("ONLY") else list(APPS)
    out = {}
    for name in only:
        cfg = APPS[name]
        path = cfg["path"]
        res = sh(
            "python3 %s --out %s/public --letter %r --accent %r --title %r --tagline %r --chips %r"
            % (ICON, path, cfg["letter"], cfg["accent"], cfg["title"], cfg["tagline"], cfg["chips"]),
            path,
        )
        index = os.path.join(path, "index.html")
        if os.path.exists(index):
            html = open(index, encoding="utf-8").read()
            html = re.sub(r'<meta name="theme-color"[^>]*>', '<meta name="theme-color" content="%s" />' % cfg["accent"], html)
            if 'name="apple-mobile-web-app-capable"' not in html:
                html = html.replace(
                    "</head>",
                    '    <meta name="apple-mobile-web-app-capable" content="yes" />\n'
                    '    <meta name="apple-mobile-web-app-status-bar-style" content="default" />\n  </head>',
                )
            open(index, "w", encoding="utf-8").write(html)
        out[name] = "ok" if res.returncode == 0 else res.stderr[-200:]
        print(name, out[name])
    print(json.dumps(out))


if __name__ == "__main__":
    main()