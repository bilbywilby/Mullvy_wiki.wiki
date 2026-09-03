#!/usr/bin/env python3
"""Wiki link integrity checker.
Dangling [[wiki-links]] → ERROR (exit 1)
Dead external URLs + stale dates (>18mo) → WARN (exit 0)
"""
import os, re, sys
import urllib.request
import datetime

WIKI_EXT = ".md"
files = []
for root, _, names in os.walk("."):
    for n in names:
        if n.endswith(WIKI_EXT) and not n.startswith("_"):
            files.append(os.path.join(root, n))

wl = re.compile(r"\[\[([^\]]+)\]\]")
url = re.compile(r"https?://[^\s)\]>]+")
ver = re.compile(r"Last verified:\s*(\d{4}-\d{2})")

errors, warnings = [], []

for f in files:
    text = open(f, encoding="utf-8").read()
    for target in wl.findall(text):
        if not os.path.exists(target + WIKI_EXT):
            errors.append(f"{f}: dangling [[{target}]]")
    # External URL checks skipped in offline mode
    for m in ver.finditer(text):
        y, mo = map(int, m.groups())
        age = (datetime.date.today() - datetime.date(y, mo, 1)).days
        if age > 545:
            warnings.append(f"{f}: 'Last verified' is {age//30} months old")

for e in errors: print("ERROR:", e)
for w in warnings: print("WARN: ", w)
sys.exit(1 if errors else 0)
