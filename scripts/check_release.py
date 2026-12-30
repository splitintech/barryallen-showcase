"""Verify the showcase release as a signed-out visitor. Uses Python's standard library."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

REPO = "splitintech/barryallen-showcase"
GITHUB = "https://github.com/" + REPO
API = "https://api.github.com/repos/" + REPO
NAMES = {"barryallen-mobile-demo.mp4": "video/mp4",
         "barryallen-mobile-preview.webp": "image/webp"}
ROOT = Path(__file__).resolve().parents[1]


def fetch(url):
    request = Request(url, headers={"User-Agent": "BarryAllen-showcase-release-check"})
    with urlopen(request, timeout=45) as response:
        if response.status != 200:
            raise ValueError(f"Unexpected HTTP {response.status} for {url}")
        return response.read(), response.headers.get_content_type()


def release_tag(readme):
    prefix = re.escape(GITHUB + "/releases/")
    tags = set(re.findall(prefix + r"tag/([\w.-]+)", readme))
    links = set(re.findall(prefix + r'download/([\w.-]+)/([\w.-]+)', readme))
    if len(tags) != 1:
        raise ValueError("Use one explicit mobile release tag in the README")
    tag = tags.pop()
    if links != {(tag, name) for name in NAMES}:
        raise ValueError("The README must link the poster and MP4 from the displayed release")
    return tag


def check_release(tag, output):
    release_page = GITHUB + "/releases/tag/" + tag
    if fetch(release_page)[1] != "text/html":
        raise ValueError("Public release page did not return HTML")
    metadata = json.loads(fetch(API + "/releases/tags/" + tag)[0])
    if metadata["draft"] or metadata["tag_name"] != tag:
        raise ValueError("Expected a published release with the linked tag")
    assets = {asset["name"]: asset for asset in metadata["assets"]}
    if output:
        output.mkdir(parents=True, exist_ok=True)
    for name, media_type in NAMES.items():
        asset = assets[name]
        address = GITHUB + "/releases/download/" + tag + "/" + name
        if asset["browser_download_url"] != address or asset["content_type"] != media_type:
            raise ValueError(f"Unexpected published media identity for {name}")
        data, served_type = fetch(address)
        digest = hashlib.sha256(data).hexdigest()
        if len(data) != asset["size"] or "sha256:" + digest != asset["digest"]:
            raise ValueError(f"Downloaded bytes differ from the release record for {name}")
        if served_type not in (media_type, "application/octet-stream"):
            raise ValueError(f"Unexpected HTTP media type {served_type} for {name}")
        if name.endswith(".webp") and (data[:4] != b"RIFF" or data[8:12] != b"WEBP"):
            raise ValueError("Invalid WebP header")
        if name.endswith(".mp4") and data[4:8] != b"ftyp":
            raise ValueError("Invalid MP4 header")
        if output:
            (output / name).write_bytes(data)
        print(f"{tag} {name}: HTTP 200, {served_type}, {len(data)} bytes, sha256={digest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published", action="store_true",
                        help="Check the README visible on the public default branch")
    parser.add_argument("--also-check-tag", help="Check a previous published release as a fallback")
    parser.add_argument("--output", type=Path, help="Save current verified media for playback testing")
    args = parser.parse_args()
    if args.published:
        if fetch(GITHUB)[1] != "text/html":
            raise ValueError("The public repository did not return HTML")
        readme = fetch("https://raw.githubusercontent.com/" + REPO + "/HEAD/README.md")[0].decode()
    else:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
    tag = release_tag(readme)
    check_release(tag, args.output)
    if args.also_check_tag and args.also_check_tag != tag:
        if not re.fullmatch(r"[\w.-]+", args.also_check_tag):
            parser.error("Expected a release tag")
        check_release(args.also_check_tag, None)


if __name__ == "__main__":
    main()
