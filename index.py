"""Writes site/index.html: a flat package index (PEP 503's links, read by uv's --find-links) of every version in
wheels.toml, PyPI's own files linked where PyPI keeps them and keco's from this repository's release of it."""

import html
import json
import os
import subprocess
import tomllib
import urllib.request
from pathlib import Path

REPO = os.environ["GITHUB_REPOSITORY"]


def link(url: str, name: str, sha256: str) -> str:
    return f'<a href="{html.escape(url)}#sha256={sha256}">{html.escape(name)}</a><br>'


def main() -> None:
    lines: list[str] = []
    for package in tomllib.loads(Path("wheels.toml").read_text())["package"]:
        name, version = package["name"], package["version"]
        with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/{version}/json") as response:
            pypi = json.load(response)
        lines += [link(f["url"], f["filename"], f["digests"]["sha256"]) for f in pypi["urls"]]
        tag = f"{name}-{version}"
        said = subprocess.run(
            ["gh", "release", "view", tag, "--repo", REPO, "--json", "assets"], capture_output=True, text=True, check=True
        )
        for asset in json.loads(said.stdout)["assets"]:
            if asset["name"].endswith(".whl"):
                digest = asset["digest"].removeprefix("sha256:")
                lines.append(link(asset["url"], asset["name"], digest))
    site = Path("site")
    site.mkdir(exist_ok=True)
    body = "\n".join(lines)
    (site / "index.html").write_text(f"<!DOCTYPE html>\n<html><body>\n{body}\n</body></html>\n")
    print(body)


main()
