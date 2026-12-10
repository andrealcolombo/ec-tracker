"""Shared helpers for the daily collection scripts."""
import datetime as dt
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = {"User-Agent": "ec-tracker (study project; github.com/andrealcolombo/ec-tracker)"}


def today():
    return dt.date.today().isoformat()


def fetch(url, timeout=40):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def load(name, default):
    p = DATA / name
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return default


def save(name, obj):
    (DATA / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def add_candidates(new):
    """Append candidate updates for the weekly review, skipping duplicates (by key)."""
    cands = load("candidates.json", [])
    keys = {c["key"] for c in cands}
    added = [c for c in new if c["key"] not in keys]
    cands.extend(added)
    save("candidates.json", cands)
    return added
