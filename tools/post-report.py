#!/usr/bin/env python3
"""Sends the progress report to decompilati.onl from this computer, for when the pipeline can't.

usage: post-report.py [--dry-run]

Run report.py first, on a commit that built and matched. The key comes from DECOMP_API_KEY or ~/.config/gtasa-pc-key,
never from the repository. The commit is the one checked out, so the working tree has to be what it says it is.
"""
import argparse
import gzip
import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
import report

API = "https://decompilati.onl/api/v1/progress"
VERSION = "compact"
KEY_FILE = os.path.join(os.path.expanduser("~"), ".config", "gtasa-pc-key")
# Cloudflare turns away urllib's default one
USER_AGENT = "gtasa-pc-matching post-report"


def api_key():
    key = os.environ.get("DECOMP_API_KEY")
    if key:
        return key
    with open(KEY_FILE) as f:
        return f.read().strip()


def git(*arguments):
    return subprocess.run(["git", *arguments], cwd=build.ROOT, capture_output=True, text=True, check=True).stdout.strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    options = parser.parse_args()
    if git("status", "--porcelain", "--", "asm", "tools"):
        sys.exit("asm/ or tools/ have changes, so the report wouldn't be the commit's")
    with open(report.REPORT, "rb") as f:
        body = f.read()
    query = {"version": VERSION, "commit": git("rev-parse", "HEAD"), "message": git("log", "-1", "--format=%s")}
    url = f"{API}?{urllib.parse.urlencode(query)}"
    print(url)
    print(f"code {json.loads(body)['measures']['matched_code']} of {json.loads(body)['measures']['total_code']} bytes")
    if options.dry_run:
        return
    request = urllib.request.Request(
        url, data=gzip.compress(body), method="POST",
        headers={
            "Authorization": f"Bearer {api_key()}", "Content-Type": "application/json", "Content-Encoding": "gzip",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(request) as response:
            print(response.read().decode())
    except urllib.error.HTTPError as error:
        sys.exit(f"{error.code}: {error.read().decode()}")


if __name__ == "__main__":
    main()
