#!/usr/bin/env python3
"""Bump Formula/trackfetch.rb to the latest bundled trackfetch release.
Run from the repository root.

    scripts/update_formula.py            # rewrite the formula in place
    GITHUB_TOKEN=... scripts/update_formula.py
"""

import hashlib
import json
import os
import pathlib
import re
import sys
import urllib.request

FORMULA = pathlib.Path("Formula/trackfetch.rb")

# Each release archive contains trackfetch and its runtime tools.
ASSETS = (
    "trackfetch-macos-arm64.tar.gz",
    "trackfetch-macos-x86_64.tar.gz",
    "trackfetch-linux-arm64.tar.gz",
    "trackfetch-linux-x86_64.tar.gz",
)


def api(path):
    request = urllib.request.Request(f"https://api.github.com{path}")
    request.add_header("Accept", "application/vnd.github+json")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def latest_release(repo):
    """Return (tag, {asset name: sha256}) for the latest release of repo."""
    release = api(f"/repos/{repo}/releases/latest")
    sums = {}
    for asset in release["assets"]:
        digest = asset.get("digest") or ""
        if digest.startswith("sha256:"):
            sums[asset["name"]] = digest.removeprefix("sha256:")
        else:  # very old releases only; hash the download instead
            with urllib.request.urlopen(asset["browser_download_url"], timeout=300) as download:
                sums[asset["name"]] = hashlib.sha256(download.read()).hexdigest()
    return release["tag_name"], sums


def bump(text, repo, asset, tag, digest):
    pattern = re.compile(
        rf'(url "https://github\.com/{re.escape(repo)}/releases/download/)'
        rf'[^/"]+/({re.escape(asset)}"\n\s*sha256 ")[0-9a-f]+"'
    )
    text, count = pattern.subn(rf'\g<1>{tag}/\g<2>{digest}"', text)
    if count != 1:
        sys.exit(f"{repo}/{asset}: expected one url/sha256 pair, found {count}")
    return text


def main():
    text = FORMULA.read_text()

    version, sums = latest_release("trackfetch/trackfetch")
    for asset in ASSETS:
        if asset not in sums:
            sys.exit(f"trackfetch/trackfetch/{asset}: missing release asset or digest")
        text = bump(text, "trackfetch/trackfetch", asset, version, sums[asset])

    text, count = re.subn(r'(?m)^  version "[^"\n]+"$', f'  version "{version.removeprefix("v")}"', text)
    if count != 1:
        sys.exit(f"expected one formula version, found {count}")

    if text == FORMULA.read_text():
        print("formula is already up to date")
        return

    FORMULA.write_text(text)
    print("formula updated")


if __name__ == "__main__":
    main()
