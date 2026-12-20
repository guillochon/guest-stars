"""Clone the Kanripo repositories listed in sources.toml into corpus/."""
import subprocess
import tomllib

from . import CORPUS, ROOT


def load_sources():
    with open(ROOT / "sources.toml", "rb") as f:
        return tomllib.load(f)["source"]


def fetch():
    CORPUS.mkdir(exist_ok=True)
    for s in load_sources():
        dest = CORPUS / s["id"]
        if dest.exists():
            continue
        print(f"cloning {s['id']} {s['title']}", flush=True)
        r = subprocess.run(
            ["git", "clone", "-q", "--depth", "1",
             f"https://github.com/kanripo/{s['id']}.git", str(dest)],
            capture_output=True, text=True)
        if r.returncode:
            print(f"  FAILED: {r.stderr.strip()[:200]}", flush=True)
