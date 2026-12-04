#!/usr/bin/env python3
"""Check tracked text and assets before publication without printing matched values."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CHECKS = {
    "contact address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "contact link": re.compile(r"(?:mailto:|tel:|linkedin\.com)", re.I),
    "education affiliation": re.compile(r"\b(?:university|college|alumni|bachelor|student)\b|\bmaster(?:'s)? of\b|https?://[^/\s]+\.edu\b", re.I),
    "telephone number": re.compile(r"(?<![\w])(?:\+?1[ .-]?)?(?:\([2-9]\d{2}\)|[2-9]\d{2})[ .-]\d{3}[ .-]\d{4}(?!\d)|(?<!\d)1[3-9]\d{9}(?!\d)"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "access token": re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(?:AKIA|ASIA)[A-Z0-9]{16}|sk-[A-Za-z0-9_-]{30,}"),
}
BLOCKED = {".pdf", ".doc", ".docx", ".heic", ".pem", ".key"}
TEXT = {".html", ".css", ".js", ".json", ".md", ".txt", ".yml", ".yaml", ".svg", ".py", ".xml"}

def jpeg_metadata(data):
    if not data.startswith(b"\xff\xd8"):
        return False
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 255:
            break
        tag = data[pos + 1]
        if tag in (217, 218):
            break
        size = int.from_bytes(data[pos + 2:pos + 4], "big")
        if size < 2:
            return True
        if tag in (225, 237, 254):  # EXIF / XMP, IPTC, comment
            return True
        pos += size + 2
    return False

def main():
    tracked = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z"]).decode().split("\0")
    failures = []
    for name in filter(None, tracked):
        path = ROOT / name
        if not path.is_file():
            continue
        if path.suffix.lower() in BLOCKED:
            failures.append((name, "private source file"))
            continue
        data = subprocess.check_output(["git", "-C", str(ROOT), "show", ":" + name])
        if path.suffix.lower() in {".jpg", ".jpeg"} and jpeg_metadata(data):
            failures.append((name, "image metadata"))
        if path.suffix.lower() not in TEXT or path.resolve() == Path(__file__).resolve():
            continue
        text = data.decode("utf-8", errors="replace")
        for category, pattern in CHECKS.items():
            if pattern.search(text):
                failures.append((name, category))
    for identity in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
        ident = subprocess.check_output(["git", "-C", str(ROOT), "var", identity]).decode()
        address = re.search(r"<([^>]+)>", ident)
        if not address or not (address.group(1) == "noreply@localhost" or address.group(1).endswith("@users.noreply.github.com")):
            failures.append((identity, "non-private commit identity"))
    if subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--verify", "HEAD"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0:
        addresses = subprocess.check_output(["git", "-C", str(ROOT), "log", "--all", "--format=%ae%n%ce"]).decode().splitlines()
        if any(address != "noreply@localhost" and not address.endswith("@users.noreply.github.com") for address in addresses):
            failures.append(("commit history", "non-private commit identity"))
    for path, category in failures:
        print("BLOCKED: {} ({})".format(path, category))
    if failures:
        return 1
    print("Public-content checks passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
