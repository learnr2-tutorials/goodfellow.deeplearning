"""Extract a chapter's text from the book's HTML page.

Usage: python3 -I tools/extract_chapter.py <page.html> <chapter.txt>

The book's pages (https://www.deeplearningbook.org/contents/<page>.html) are
pdf2htmlEX renderings: each printed line is a div with class "t", and spacing
inside a line is a span with class "_". This script writes one output line per
printed line, turning only spacers wider than 4 px into spaces (narrower ones
are kerning). Equations come out as scattered symbols; read them on the page.
Keep the downloaded page and the text outside the package, in
sources/goodfellow.deeplearning/.
"""
import re
import sys
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0; self.lines = []; self.cur = None; self.stack = []
    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class", "") or ""
        is_t = tag == "div" and cls.split()[:1] == ["t"]
        if tag == "div":
            self.stack.append(is_t)
            if is_t:
                self.cur = []
        if tag == "span" and self.cur is not None and "_" in cls.split():
            ks = [c[1:] for c in cls.split() if c.startswith("_") and c[1:].isdigit()]
            if ks and GAP.get(ks[0], 0) > 4.0:
                self.cur.append(" ")
    def handle_endtag(self, tag):
        if tag == "div" and self.stack:
            was_t = self.stack.pop()
            if was_t and self.cur is not None:
                self.lines.append("".join(self.cur)); self.cur = None
    def handle_data(self, data):
        if self.cur is not None:
            self.cur.append(data)

raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
GAP = {}
for name, kind, val in re.findall(r"\._(\d+)\{(margin-left|width):(-?[\d.]+)px;?\}", raw):
    GAP[name] = float(val) if kind == "width" else -1.0
p = P()
p.feed(raw)
out = "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in p.lines)
open(sys.argv[2], "w", encoding="utf-8").write(out)
print(len(p.lines), "lines")
