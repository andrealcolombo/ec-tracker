"""Check every tracked legislative procedure against the European Parliament Open Data API (v2).

- Source: https://data.europarl.europa.eu/api/v2/procedures/{YYYY-NNNN}
- First time a procedure is seen: its events are stored as a baseline, nothing is added.
- Later runs: new *significant* events (votes, decisions, tabled reports, agreements,
  signature, publication) are added to the card timeline automatically, with an entry in
  the "novita" update log. The card status is NOT changed automatically: a candidate is
  written for the weekly review instead.
"""
import json
import re
import time

from common import add_candidates, fetch, load, save, today, DATA

API = "https://data.europarl.europa.eu/api/v2/procedures/{}?format=application%2Fld%2Bjson"
OEIL = "https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference={}"
SIGNIFICANT = re.compile(r"VOTE|DECISION|TABLED|ADOPT|AGREEMENT|SIGN|PUBLICATION|FINAL|POSITION", re.I)
NOISE = re.compile(r"AMENDMENT|DEPOT|RAPPORTEUR|REFERRAL|ANNOUNCEMENT|DEBATE", re.I)


def val(x):
    if isinstance(x, dict):
        return x.get("@value") or x.get("value") or ""
    if isinstance(x, list):
        return val(x[0]) if x else ""
    return x or ""


def act_type(ev):
    t = val(ev.get("had_activity_type"))
    t = t.rsplit("/", 1)[-1].rsplit("#", 1)[-1]
    return t or ev.get("type", "")


def fase_for(t):
    u = t.upper()
    if "COUNCIL" in u:
        return "consiglio"
    if re.search(r"SIGN|PUBLICATION|FINAL", u):
        return "adozione"
    if re.search(r"AGREEMENT|TRILOG|INTERINSTITUTIONAL", u):
        return "accordo"
    return "pe"


def label(t):
    return re.sub(r"[_\-]+", " ", t).strip().capitalize()


def main():
    D = json.loads((DATA / "data.json").read_text(encoding="utf-8"))
    state = load("ep_state.json", {})
    added_events, cands, errors = 0, [], []
    for card in D["iniziative"]:
        m = re.search(r"(\d{4})/(\d{4})\(([A-Z]{3})\)", card.get("procedura", ""))
        if not m or card.get("ruolo") != "mandato":
            continue
        ref = f"{m.group(1)}/{m.group(2)}({m.group(3)})"
        pid = f"{m.group(1)}-{m.group(2)}"
        try:
            js = json.loads(fetch(API.format(pid)))
        except Exception as e:  # network or 404: keep going
            errors.append(f"{ref}: {e}")
            continue
        time.sleep(0.7)  # stay well below the API limit (500 requests / 5 min)
        proc = (js.get("data") or [{}])[0]
        events = proc.get("consists_of") or []
        seen = set(state.get(pid, {}).get("seen", []))
        first = pid not in state
        new_seen = set(seen)
        for ev in events:
            eid = ev.get("id") or ev.get("activity_id")
            if not eid:
                continue
            new_seen.add(eid)
            if first or eid in seen:
                continue
            t, d = act_type(ev), str(val(ev.get("activity_date")))[:10]
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) or NOISE.search(t) or not SIGNIFICANT.search(t):
                continue
            text = f"European Parliament record: {label(t)}."
            if any(e.get("data") == d and e.get("testo") == text for e in card["eventi"]):
                continue
            card["eventi"].append({"data": d, "fase": fase_for(t), "testo": text})
            card["aggiornato"] = today()
            D.setdefault("novita", []).append({
                "data": today(), "id": card["id"], "tipo": "upd",
                "testo": f"New step recorded by the European Parliament: {label(t)} ({d}).",
                "fonte": {"label": f"OEIL {ref}", "url": OEIL.format(ref)},
            })
            cands.append({"key": f"ep:{eid}", "date": today(), "source": "European Parliament Open Data",
                          "card": card["id"], "title": f"{ref}: {label(t)} on {d}",
                          "url": OEIL.format(ref),
                          "note": "Event added to the timeline automatically. Check whether status, next step or content must change."})
            added_events += 1
        state[pid] = {"ref": ref, "card": card["id"], "seen": sorted(new_seen), "current_stage": str(val(proc.get("current_stage")))}
    save("ep_state.json", state)
    if added_events:
        (DATA / "data.json").write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    add_candidates(cands)
    print(f"procedures checked: {len(state)}; events added: {added_events}; errors: {len(errors)}")
    for e in errors:
        print("  error", e)


if __name__ == "__main__":
    main()
