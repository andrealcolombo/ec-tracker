# Weekly review (run by Claude, inside Andrea's subscription)

The daily GitHub Action does the mechanical work for free: it records new European Parliament
steps on tracked procedures and collects Council and Commission news as candidates.
The weekly review adds the judgement: substance, targets, status, new initiatives.

## Token budget (read first)
- `data/data.json` is large (~1.3 MB). NEVER read or print it whole. Work on it only with short
  Python snippets that load it, print or change single cards by id, and save it.
- If `data/candidates.md` lists 0 open items, stop at once: no commit, report "nothing to review".
- At most 15 candidates opened per run (matched items first); leave the rest for next week.
- At most 3 new cards per run. For existing cards, change only the fields the news affects;
  rewrite `background` only if the substance changed.
- One WebFetch per candidate, a second only if the first is unclear. No broad web searches.

## Steps
1. Read `data/candidates.md` (open candidates) and `data/candidates.json`.
2. For each candidate that matters, open its link (WebFetch) and, if needed, one or two
   confirming sources (Council register, OEIL, EUR-Lex, DG website, press-release PDF).
   Ignore noise (sanctions listings, media advisories, items outside the tracker's scope).
3. Update `data/data.json`:
   - existing cards: status (`stato`), next step (`prossimo`), events, targets, content, sources;
     set `aggiornato` to today on every card changed materially;
   - new initiatives of the mandate: complete cards (same fields as existing ones, ASCII id with
     DG prefix), with `aggiornato` and `nuovo` set to today;
   - append one `novita` entry per change: {data, id, tipo "new"/"upd", testo, fonte {label, url}};
   - ENER cards also keep `lettura`, `background`, `concetti` (ids from `primer`).
   - every card (new or materially changed) must teach, not just list: `background` (2-4 short
     paragraphs on how the instrument works and the problem it solves), `lettura` (why it
     matters, 1-2 sentences), and each `target` `t` written as full sentences explaining what
     the figure measures and why. See `ops/PEDAGOGY_BRIEF.md`.
   - add any new acronym to `acronimi` {ACR: official expansion}; the page spells it out at first use.
   - set `meta.aggiornato`, increment `meta.versione`, add a `meta.changelog` entry.
4. Mark every reviewed candidate in `data/candidates.json` with `"reviewed": "<today>"`;
   delete reviewed candidates older than 60 days. Re-run `python scripts/digest.py`.
5. Validate (`python -c "import json;json.load(open('data/data.json'))"`, `python scripts/build.py`),
   commit and push to `main`. The push triggers the site rebuild.

## Rules
Truth first: never invent COM/procedure/regulation numbers, dates, names, figures or URLs; use
only URLs actually seen; doubts go in `verifica`; approximate figures start with "≈".
Short sentences, own paraphrase, page text in English.
