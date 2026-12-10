# Brief: a study page for each political priority

The tracker (data in /home/claude/ec-tracker/data/data.json) groups the Commission's 2024-2029 initiatives under the seven headings of Ursula von der Leyen's Political Guidelines 2024-2029 (`priorita`, ids p1-p7; each card in `iniziative` has `prio`). The reader is an economist preparing the Commission's internal AD6 competition. He wants, for each priority: an overview that makes him understand the political logic, the main targets, and the initiatives organised by theme.

For each priority assigned to you, produce:

1. **`overview`**: 3 to 5 short paragraphs (2-4 sentences each). What the heading of the Political Guidelines promises, the problem diagnosis behind it (e.g. the Draghi and Letta reports for competitiveness), the flagship commitments, and how the Commission has turned them into strategies and laws so far (work programmes 2025 and 2026, key strategies). Explain, don't list. Spell out each acronym at first use.
2. **`target`**: 4 to 8 headline targets or figures linked to the priority, as `{"v": "figure", "t": "one or two sentences: what it measures, the deadline, and whether it is legally binding or a political aim", "fonte": {"label": "...", "url": "..."}}`. Take them from the Political Guidelines, the mission letters, Commission strategies, or adopted EU law. Every target needs a source you actually opened or found in search results. If a figure is still a proposal, say so in `t`.
3. **`documenti`**: the 3 to 6 key reference documents for the priority: `{"titolo": "...", "data": "YYYY-MM-DD or YYYY-MM", "url": "..."}`. Only URLs you actually saw.
4. **`temi`**: 3 to 7 themes that organise the priority's initiatives, as `{"id": "short-ascii-id", "titolo": "...", "testo": "one or two sentences on what the theme is about"}`. Build them from the actual cards (read their `titolo`, `sintesi`, `dg`), so that each theme has at least 2 cards where possible.
5. **`assegna`**: map EVERY card with `ruolo` == "mandato" and that `prio` to one theme id: `{"card-id": "theme-id"}`.
6. **`acronyms`**: every acronym you use, with its official expansion.

## Accuracy rules (strict)
- Never invent quotes, figures, dates, document titles or URLs. If you cannot verify a target, leave it out.
- Paraphrase in your own words; at most one short quote (under 15 words) per source.
- Searches are shared with other agents: keep them targeted. The Political Guidelines PDF is on commission.europa.eu; work programmes too.
- English, sentences of about 20 words or fewer, concrete.
- Note any doubt in `verifica` (a string per priority).

## Output
Do NOT edit data.json. Write ONE JSON file at the path given in your task:
```
{ "priorities": { "p1": { "overview": [..], "target": [..], "documenti": [..], "temi": [..], "assegna": {..}, "verifica": "" } }, "acronyms": {..} }
```
Validate the JSON before finishing. Final reply: short summary and doubts.
