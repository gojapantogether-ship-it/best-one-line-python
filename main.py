import os

LINE = "s='s=%r;print(s%%s)';print(s%s)"

outdir = os.environ.get("MAKEFUN_OUTPUT", "/output")
try:
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
except OSError:
    outdir = "output"
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")

with open(path, "w") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
print(LINE)
