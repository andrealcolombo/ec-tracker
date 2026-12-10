"""Write data/candidates.md: the open candidates, grouped by card, for the weekly review."""
import json
from collections import defaultdict

from common import load, DATA

cands = [c for c in load("candidates.json", []) if not c.get("reviewed")]
D = json.loads((DATA / "data.json").read_text(encoding="utf-8"))
titles = {c["id"]: c["titolo"] for c in D["iniziative"]}
by = defaultdict(list)
for c in cands:
    by[c.get("card") or ""].append(c)
lines = ["# Open candidates for the weekly review", "",
         f"{len(cands)} items not yet reviewed. Matched items first, then unmatched ones (possible new initiatives or noise).", ""]
for card in sorted(by, key=lambda k: (k == "", k)):
    lines.append(f"## {titles.get(card, 'No matching card')}" + (f" (`{card}`)" if card else ""))
    for c in by[card]:
        lines.append(f"- {c['date']} · {c['source']} · [{c['title']}]({c['url']})" + (f" — {c['note']}" if c.get("note") else ""))
    lines.append("")
(DATA / "candidates.md").write_text("\n".join(lines), encoding="utf-8")
print("digest:", len(cands), "open candidates")
