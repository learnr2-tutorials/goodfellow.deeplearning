"""Fill each question() whose text is "AUTO" with a plain-text copy of the
prompt above it: everything between the exercise's ### heading and the
question chunk, with Markdown, backticks, and fences removed.

Usage: python tools/fill_questions.py inst/tutorials/<slug>/<slug>.qmd

Rewrites the file in place. Run it after editing a prompt, so that the saved
answers always show what was asked. Write prompts without LaTeX, since this
script copies math as typed.
"""
import re
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()


def plain(md):
    md = re.sub(r"^```[^\n]*\n(.*?)^```\s*$", r"\1", md, flags=re.S | re.M)
    md = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    md = md.replace("**", "").replace("`", "")
    md = re.sub(r"(?<![A-Za-z0-9])\*([^*\n]+)\*(?![A-Za-z0-9])", r"\1", md)
    md = re.sub(r"\s+", " ", md).strip()
    return md.replace("\\", "\\\\").replace('"', '\\"')


out, pos = [], 0
pattern = re.compile(r'^```\{r\}\n#\| label: [^\n]+\n#\| echo: false\nlearnr2::question\(\n  "AUTO",', re.M)
for m in pattern.finditer(text):
    head = text.rfind("\n### ", 0, m.start())
    prompt = text[text.index("\n", head + 1) + 1:m.start()]
    out.append(text[pos:m.start()])
    out.append(m.group(0).replace('"AUTO"', '"' + plain(prompt) + '"'))
    pos = m.end()
out.append(text[pos:])
open(path, "w", encoding="utf-8").write("".join(out))
print(f"filled {len(pattern.findall(text))} question(s)")
