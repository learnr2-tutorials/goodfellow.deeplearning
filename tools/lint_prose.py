"""Flag prose that breaks the collection's rules for prompts and drops.

Usage: python tools/lint_prose.py inst/tutorials/<slug>/<slug>.qmd

For every exercise it reports: a prompt over 45 words (the rule is about 40);
a knowledge drop over two sentences; a semicolon, exclamation mark, or
question mark in a drop; a number in backticks in a drop; and a count of voice
questions other than three. It prints nothing for a clean exercise. It is a
helper, not a judge: read every flagged line yourself.
"""
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
body = re.sub(r"^(`{3,})[^\n]*\n.*?^\1\s*$", "", text, flags=re.S | re.M)

voice = len(re.findall(r"allow_audio = TRUE", text))
if voice != 3:
    print(f"voice questions: {voice}, expected 3")

section = None
for part in re.split(r"^(## .*|### Exercise \d+)\s*$", body, flags=re.M):
    if part.startswith("## "):
        section = part[3:]
        continue
    if part.startswith("### Exercise"):
        name = f"{section} / {part[4:]}"
        continue
    if section in (None, "Student Information", "Your Answers") or "name" not in dir() or (section == "Introduction" and name.endswith("Exercise 1")):
        continue
    pieces = re.split(r"^###\s*$", part, flags=re.M)
    if len(pieces) < 3:
        continue
    prompt = re.sub(r"In the (R|bash) Terminal, run .*|CP/CR\.|Take a screenshot.*|Render\.", "", pieces[0])
    words = len(prompt.split())
    if words > 45:
        print(f"{name}: prompt has {words} words")
    drop = " ".join(pieces[-1].split())
    sentences = [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z*0-9])", drop) if s]
    if len(sentences) > 2:
        print(f"{name}: drop has {len(sentences)} sentences")
    for ch, label in ((";", "semicolon"), ("!", "exclamation mark"), ("?", "question mark")):
        if ch in drop:
            print(f"{name}: drop has a {label}")
    if re.search(r"`[-+]?\d[\d.,eE+-]*`", drop):
        print(f"{name}: drop has a number in backticks")
