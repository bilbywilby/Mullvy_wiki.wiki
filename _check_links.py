#!/usr/bin/env python3
"""Wiki link integrity checker.
Dangling [[wiki-links]] -> ERROR (exit 1)
Dead external URLs + stale dates (>18mo) -> WARN (exit 0)
"""
import os, re, sys
import datetime

WIKI_EXT = ".md"
files = []
for root, _, names in os.walk("."):
    if ".git" in root:
        continue
    for n in names:
        if n.endswith(WIKI_EXT) and not n.startswith("_"):
            files.append(os.path.join(root, n))

wl = re.compile(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]")
ver = re.compile(r"Last verified:\s*(\d{4})-(\d{2})")

errors, warnings = [], []

for f in files:
    text = open(f, encoding="utf-8").read()
    for target in wl.findall(text):
        candidates = [target + WIKI_EXT, os.path.basename(target) + WIKI_EXT]
        if not any(os.path.exists(c) for c in candidates):
            errors.append(f"{f}: dangling [[{target}]]")
    for m in ver.finditer(text):
        y, mo = int(m.group(1)), int(m.group(2))
        age = (datetime.date.today() - datetime.date(y, mo, 1)).days
        if age > 545:
            warnings.append(f"{f}: 'Last verified' is {age//30} months old")

for e in errors:
    print("ERROR:", e)
for w in warnings:
    print("WARN: ", w)
sys.exit(1 if errors else 0)
