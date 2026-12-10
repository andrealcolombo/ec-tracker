"""Collect new press releases and news items and match them to tracker cards.

Sources (all public, no key needed):
- Council of the EU press releases, RSS: https://www.consilium.europa.eu/en/rss/pressreleases.ashx
- European Commission news listing: https://commission.europa.eu/news-and-media/news_en
Nothing is written to the cards here: every item becomes a *candidate* for the weekly
review (data/candidates.json), with the best-matching card if one is found.
"""
import html
import json
import re
import xml.etree.ElementTree as ET

from common import add_candidates, fetch, load, save, today, DATA

COUNCIL_RSS = "https://www.consilium.europa.eu/en/rss/pressreleases.ashx"
COMM_NEWS = "https://commission.europa.eu/news-and-media/news_en"
STOP = set("the a an of and for on in to with by from at its new eu european union commission council proposal regulation directive "
           "package strategy plan act action communication framework review revision 2025 2026 2027 2028 2034 rules".split())


def words(s):
    return {w for w in re.findall(r"[a-z0-9]{3,}", s.lower()) if w not in STOP}


def index_cards(D):
    idx = []
    for c in D["iniziative"]:
        if c.get("ruolo") != "mandato":
            continue
        keys = words(" ".join([c["titolo"], c.get("breve", ""), c.get("pacchetto", "")]))
        refs = {r for r in [c.get("com", ""), c.get("procedura", "")] if r}
        idx.append((c["id"], keys, refs))
    return idx


def best_match(idx, text):
    w = words(text)
    best, score = "", 0.0
    for cid, keys, refs in idx:
        if any(r and r.split(";")[0].strip() in text for r in refs):
            return cid, 1.0
        if not keys:
            continue
        s = len(w & keys) / len(keys)
        if s > score:
            best, score = cid, s
    return (best, round(score, 2)) if score >= 0.5 else ("", round(score, 2))


def council(idx):
    out = []
    root = ET.fromstring(fetch(COUNCIL_RSS))
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        desc = html.unescape(re.sub("<[^>]+>", " ", it.findtext("description") or ""))
        date = (it.findtext("pubDate") or "")[:16]
        if not link:
            continue
        cid, sc = best_match(idx, title + " " + desc)
        out.append({"key": "council:" + link, "date": today(), "published": date, "source": "Council press release",
                    "card": cid, "match": sc, "title": title, "url": link, "note": desc.strip()[:300]})
    return out


def commission(idx):
    out = []
    page = fetch(COMM_NEWS)
    for m in re.finditer(r'href="(?:https://commission\.europa\.eu)?(/news-and-media/news/[^"#?]+)"[^>]*>(.*?)</a>', page, re.S):
        link = "https://commission.europa.eu" + m.group(1)
        title = html.unescape(re.sub("<[^>]+>", " ", m.group(2))).strip()
        title = re.sub(r"\s+", " ", title)
        if len(title) < 15:
            continue
        cid, sc = best_match(idx, title)
        out.append({"key": "comm:" + link, "date": today(), "source": "Commission news",
                    "card": cid, "match": sc, "title": title, "url": link, "note": ""})
    return out


def main():
    D = json.loads((DATA / "data.json").read_text(encoding="utf-8"))
    idx = index_cards(D)
    items, errors = [], []
    for name, fn in [("council", council), ("commission", commission)]:
        try:
            items += fn(idx)
        except Exception as e:
            errors.append(f"{name}: {e}")
    added = add_candidates(items)
    print(f"news items found: {len(items)}; new candidates: {len(added)}; errors: {errors}")


if __name__ == "__main__":
    main()
