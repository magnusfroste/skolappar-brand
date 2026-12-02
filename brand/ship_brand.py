#!/usr/bin/env python3
"""Committar och pushar varumärkesändringarna i alla appar."""
import json
import os
import subprocess
import urllib.request

ENV = "/opt/data/.env"
TOKEN = ""
for line in open(ENV, encoding="utf-8"):
    if line.startswith("GITHUB_API_KEY="):
        TOKEN = line.split("=", 1)[1].strip().strip('"').strip("'")

PATHS = {
    "geogeniet": "/opt/data/cache/scratch/geogeniet",
    "brickpussel": "/opt/data/projects/brickpussel",
    "mathmaster": "/opt/data/projects/mathmaster",
    "multiply-magic": "/opt/data/projects/multiply-magic",
    "wordris": "/opt/data/projects/wordris",
    "codeadventure": "/opt/data/projects/codeadventure",
    "glosboken": "/opt/data/projects/glosboken",
}


def api(url, method="GET", payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": "Bearer " + TOKEN,
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": "hermes-agent",
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode() or "{}")


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, timeout=600)


def ensure_repo(name):
    try:
        api("https://api.github.com/repos/magnusfroste/" + name)
        return "fanns"
    except Exception:
        pass
    try:
        api("https://api.github.com/user/repos", "POST", {
            "name": name,
            "description": "Öppen källkod · Skolappar",
            "private": False,
            "has_issues": True,
        })
        return "skapad"
    except Exception as exc:
        return "fel: %s" % exc


for name, path in PATHS.items():
    if not os.path.isdir(os.path.join(path, ".git")):
        sh("git init -q -b port/self-hosted", path)
    sh("git checkout -q -B port/self-hosted", path)
    sh("git add -A", path)
    sh('git -c user.email=agent@froste.eu -c user.name=Hermes commit -q -m "brand: Skolappar-ikoner, og.png och theme-color"', path)
    estado = ensure_repo(name)
    remote = sh("git remote", path).stdout.split()
    if "origin" not in remote:
        sh("git remote add origin git@github.com:magnusfroste/%s.git" % name, path)
    push = sh("git push -q -u origin port/self-hosted 2>&1 | tail -3", path)
    print(f"{name:14} repo={estado:8} push={'ok' if not push.stdout.strip() else push.stdout.strip()[:80]}")