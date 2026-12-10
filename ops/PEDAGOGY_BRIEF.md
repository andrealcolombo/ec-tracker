# Brief: make the cards teach, not just list

The tracker (data in /home/claude/ec-tracker/data/data.json, key `iniziative`) is a study tool for an economist (PhD in economics, works at the European Commission) preparing the Commission's internal AD6 competition. He is not a specialist in every policy field. He wants to UNDERSTAND the substance, not memorise numbers. Today many cards show bare figures such as "≤ 50% — electricity price relief: max share of wholesale price, on max half of consumption", which nobody can understand without background.

Your job, for every card (`ruolo` = "mandato", and also the context acts `ruolo` = "contesto") of the DGs assigned to you:

1. **Rewrite each `target` entry so it explains itself.** Keep `v` short (the figure as it is). Rewrite `t` as one or two full sentences: what the number measures, what it applies to, and why it is set that way (the logic or trade-off). Example for the CISAF case: v "≤ 50%"; t "Member States may cut energy-intensive firms' electricity bills by up to half of the average wholesale price, and only on half of each firm's consumption. The firm still pays for most of its power, so it keeps an incentive to save energy and the subsidy does not distort competition too much." Do not change the figure. If the figure is doubtful (starts with ≈ or the card's `verifica` flags it), keep the doubt.
2. **Add `background`**: 2 to 4 short paragraphs (each 2-4 sentences) explaining the mechanism or policy logic behind the file for a learner: how the instrument works, the economic or institutional problem it addresses, who does what, and how it connects to what existed before. Explain jargon in plain words. If the card already has `background` (energy cards), keep it unless it is unclear; improve it only if needed.
3. **Add `lettura`**: one or two sentences, "Why it matters": the big-picture significance (for the single market, competitiveness, the budget, citizens, etc.).
4. **Acronyms**: list in `acronyms` every acronym your cards use (in any field), with its expansion as officially written (e.g. "CISAF": "Clean Industrial Deal State Aid Framework"). In the text you write, spell out an acronym the first time it appears in `background`.
5. **DG headline figures**: for each of your DGs (key `dg`, field `head`, 3 entries {v, t}), rewrite `t` as a self-explaining sentence in the same way, keeping `v`.

## Accuracy rules (strict)
- Explanations may draw on well-established knowledge of EU law, institutions and economics. But any NEW fact or number must come from a source you actually found; otherwise leave it out. Never invent figures, dates, legal references or URLs.
- If you are not sure how a mechanism works, check it with a search (keep searches targeted; the search budget is shared with other agents) or describe it more generally. If a doubt remains, write it in `verifica_add` for that card.
- English, short sentences (max about 20 words), your own words, no marketing tone. Be concrete: prefer an example to an abstraction.

## Output
Do NOT edit data.json. Write ONE JSON file at the path given in your task:
```
{
  "cards": { "<card id>": { "target": [ {"v": "...", "t": "..."} ], "background": ["...", "..."], "lettura": "...", "verifica_add": "" } },
  "dg_head": { "<DG id>": [ {"v": "...", "t": "..."}, {...}, {...} ] },
  "acronyms": { "ACR": "Expansion" }
}
```
Include every card of your DGs, including those with an empty `target` (give background and lettura anyway). Validate the JSON before finishing. Final reply: number of cards done, and any doubts.
