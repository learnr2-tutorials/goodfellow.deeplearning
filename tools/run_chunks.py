"""Run every {python} chunk of a tutorial, in order, in one shared session, the
way the rendered page does, and print what each chunk shows.

Usage: python tools/run_chunks.py inst/tutorials/<slug>/<slug>.qmd [outdir]

Each chunk's printed output, and the value of its last line when that line is
an expression, appear under the chunk's label. Each figure is saved as
<outdir>/<label>.png (default outdir: a new temporary directory, named at the
end), so that drops and alt text can be checked against the real plot. The
script runs in a temporary copy of the tutorial's folder, so data/ paths work
and nothing is written into the package. It reports each chunk's run time and
the total, which should stay well under 15 seconds.

Every number in a knowledge drop, an answer's output, or alt text must come
from this output, never from memory.
"""
import ast
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
import time

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

qmd = os.path.abspath(sys.argv[1])
outdir = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else tempfile.mkdtemp(prefix="chunks-")
os.makedirs(outdir, exist_ok=True)
text = open(qmd, encoding="utf-8").read()
chunks = re.findall(r"^```\{python\}\n(.*?)^```\s*$", text, flags=re.M | re.S)

work = tempfile.mkdtemp(prefix="tutorial-")
src_dir = os.path.dirname(qmd)
if os.path.isdir(os.path.join(src_dir, "data")):
    shutil.copytree(os.path.join(src_dir, "data"), os.path.join(work, "data"))
os.chdir(work)

ns = {"__name__": "__main__"}
total = 0.0
for chunk in chunks:
    label = re.search(r"^#\|\s*label:\s*(\S+)", chunk, flags=re.M)
    label = label.group(1) if label else "(no label)"
    code = "\n".join(l for l in chunk.splitlines() if not l.startswith("#|"))
    tree = ast.parse(code)
    last = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last = ast.Expression(tree.body.pop().value)
    buf = io.StringIO()
    t0 = time.perf_counter()
    with contextlib.redirect_stdout(buf):
        exec(compile(tree, label, "exec"), ns)
        value = eval(compile(last, label, "eval"), ns) if last is not None else None
    dt = time.perf_counter() - t0
    total += dt
    print(f"===== {label} ({dt:.2f}s)")
    if buf.getvalue():
        print(buf.getvalue().rstrip())
    if value is not None:
        print(repr(value))
    for i, num in enumerate(plt.get_fignums()):
        name = label if i == 0 else f"{label}-{i}"
        plt.figure(num).savefig(os.path.join(outdir, name + ".png"), dpi=80)
        print(f"[figure saved: {os.path.join(outdir, name + '.png')}]")
    plt.close("all")

print(f"\nTotal Python time: {total:.2f}s. Figures in {outdir}")
