"""setup_new_pc.py: makes the project's tools work where the folder lies now. Safe to run again.

Run it with the Python that the tools shall use (Windows, 3.12 or newer, with requests and pillow):
  "C:/path/to/python.exe" -I "X:/path/to/project/tools/setup_new_pc.py"

It writes the new project folder and the new Python into the tools, briefs and written orders, and finds claude.exe for brake.py.
It doesn't touch the manuals, the check reports, progress.md, instructions.md or the pause flag.
"""
import glob, json, os, re, shutil, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
MEMO = ROOT / "tools" / "state" / "paths.json"          # what the files say at the moment
bad = []

old = {"root": r"D:\Omar Games", "python": "D:/Python312/python.exe"}
if MEMO.exists():
    old = json.loads(MEMO.read_text("utf-8"))
new = {"root": str(ROOT), "python": sys.executable.replace("\\", "/")}

if os.name != "nt":
    sys.exit("STOP: the tools work on Windows only.")
if "WindowsApps" in sys.executable:
    sys.exit("STOP: this is the Microsoft Store Python. Install the normal one from python.org and run this again with it.")
if re.search(r'["$`%]', new["root"] + new["python"]):
    sys.exit("STOP: the folder names hold one of the characters \" $ ` %. Move the project to a simple path.")
if len(new["root"]) > 85:
    bad.append(f"the project path has {len(new['root'])} characters; files inside need up to 160 more and Windows allows 260. Use a shorter path.")
for name, pkg in (("requests", "requests"), ("PIL", "pillow")):
    try:
        __import__(name)
    except ImportError:
        bad.append(f'{pkg} is missing. Run: "{new["python"]}" -m pip install {pkg}   (without --user: the tools run Python with -I)')

T = ROOT / "tools"
files = [T / "gm"] + [Path(p) for pat in ("*.py", "*.md", "*.sh", "start/*.md") for p in glob.glob(str(T / pat))] + [Path(p) for p in glob.glob(str(ROOT / "briefs" / "*.md"))]
files = [f for f in files if f.name != Path(__file__).name]
pairs = [(old["python"], new["python"]), (old["root"], new["root"]), (old["root"].replace("\\", "/"), new["root"].replace("\\", "/"))]
pairs = [(a.encode(), b.encode()) for a, b in pairs]
rx = re.compile(b"|".join(re.escape(a) for a, _ in sorted(pairs, key=lambda p: -len(p[0]))))
table = dict(pairs)
changed = 0
for f in files:
    s = f.read_bytes()
    t = rx.sub(lambda m: table[m[0]], s)                # one pass, so nothing is replaced twice
    if t != s:
        tmp = f.with_name(f.name + ".new")
        tmp.write_bytes(t)
        os.replace(tmp, f)
        changed += 1
MEMO.write_text(json.dumps(new), "utf-8")

exe = Path(os.environ["USERPROFILE"]) / ".local" / "bin" / "claude.exe"
exe = str(exe) if exe.exists() else shutil.which("claude.exe")
if exe:
    b = T / "brake.py"
    s = b.read_text("utf-8")
    line = f"CLAUDE = Path({json.dumps(exe.replace(chr(92), '/'), ensure_ascii=False)})"
    t = re.sub(r"(?m)^CLAUDE = .*$", lambda m: line, s, count=1)
    if t != s:
        b.write_text(t, "utf-8", newline="\n")
else:
    bad.append("claude.exe was not found, so brake.py can't read the weekly figure. Install Claude Code with the native installer and run this again.")

free = shutil.disk_usage(ROOT).free / 1e9
if free < 10:
    bad.append(f"only {free:.1f} GB free on the project's drive; the picture collector stops below 2.5 GB.")

n = [d for d in glob.glob(str(ROOT / "games" / "[0-9]*")) if os.path.isdir(d)]
full = [d for d in n if len(glob.glob(d + "/[01][0-9]-*.md")) == 13 and os.path.exists(d + "/images/index.md")]
work = [d for d in n if os.path.isdir(d + "/_work")]
print(f"project: {new['root']}\npython:  {new['python']}\nclaude:  {exe}\nfiles rewritten: {changed}\ngames: {len(n)} folders, {len(full)} with all 13 files, {len(work)} with _work; {free:.0f} GB free")
print("\n".join("PROBLEM: " + x for x in bad) if bad else "OK: the tools are ready.")
sys.exit(1 if bad else 0)
