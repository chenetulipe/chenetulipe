#!/usr/bin/env python3
"""Met à jour la section « Activité récente » et le total d'étoiles du README."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

USER = "chenetulipe"
ORGS = ["Grimoire-du-Coeur"]
EXTRA_REPOS = ["gc-ultimate117/SMT-Synchronicity-FR-PC"]
EXCLUDED_REPOS = {
    f"{USER}/{USER}".lower(),
    "grimoire-du-coeur/.github",
    "grimoire-du-coeur/wolfsona",
    f"{USER}/megaten-traductions-francaises",
    f"{USER}/dds1-fr-ps2",
}
MAX_ROWS = 6
MAX_DESC_LEN = 90

README = Path(__file__).resolve().parent.parent / "README.md"
REPOS_MARKERS = ("<!-- REPOS:START -->", "<!-- REPOS:END -->")
STARS_MARKERS = ("<!-- STARS:START -->", "<!-- STARS:END -->")
API = "https://api.github.com"


def fetch(path: str):
    req = urllib.request.Request(
        f"{API}/{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-readme-updater",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def collect() -> list[dict]:
    repos: dict[str, dict] = {}
    sources = [f"users/{USER}/repos?per_page=100&type=owner"]
    sources += [f"orgs/{org}/repos?per_page=100&type=public" for org in ORGS]
    for src in sources:
        for repo in fetch(src):
            repos[repo["full_name"]] = repo
    for full_name in EXTRA_REPOS:
        repos[full_name] = fetch(f"repos/{full_name}")
    return [
        r
        for r in repos.values()
        if not r.get("fork")
        and not r.get("private")
        and not r.get("archived")
        and r["full_name"].lower() not in EXCLUDED_REPOS
    ]


def clean(text: str | None) -> str:
    if not text:
        return ""
    cleaned = " ".join(text.replace("|", "\\|").split())
    if len(cleaned) > MAX_DESC_LEN:
        return cleaned[: MAX_DESC_LEN - 1].rstrip() + "…"
    return cleaned


def format_date(iso_date: str) -> str:
    y, m, d = iso_date[:10].split("-")
    return f"{d}/{m}/{y}"


def render(repos: list[dict]) -> str:
    repos = sorted(repos, key=lambda r: r["pushed_at"], reverse=True)[:MAX_ROWS]
    lines = [
        "| Projet | Description | Langage | Étoiles | Mis à jour |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    for r in repos:
        lang = f"`{r['language']}`" if r.get("language") else ""
        stars = r.get("stargazers_count", 0)
        lines.append(
            "| **[{name}]({url})** | {desc} | {lang} | {stars} | {date} |".format(
                name=r["name"],
                url=r["html_url"],
                desc=clean(r.get("description")),
                lang=lang,
                stars=f"★ {stars}" if stars else "0",
                date=format_date(r["pushed_at"]),
            )
        )
    return "\n".join(lines)


def render_total_stars(repos: list[dict]) -> str:
    total = sum(r.get("stargazers_count", 0) for r in repos)
    return (
        f"![Étoiles au total](https://img.shields.io/badge/"
        f"%C3%89toiles_au_total-{total}-CE1126?style=flat-square&logo=github&labelColor=0D0D0D)"
    )


def replace_section(content: str, markers: tuple[str, str], body: str) -> str:
    start, end = markers
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(content):
        raise SystemExit(f"Marqueurs {start} / {end} introuvables dans le README.")
    return pattern.sub(lambda _: f"{start}\n{body}\n{end}", content)


def main() -> int:
    repos = collect()
    content = README.read_text(encoding="utf-8")
    updated = replace_section(content, REPOS_MARKERS, render(repos))
    updated = replace_section(updated, STARS_MARKERS, render_total_stars(repos))
    if updated != content:
        README.write_text(updated, encoding="utf-8")
        print("README mis à jour.")
    else:
        print("Aucun changement.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
