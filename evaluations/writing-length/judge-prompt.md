You grade one reply in a writing eval. The scenario below is what the writer answered, the rubric lists what the reply must contain and what counts as unnecessary, and the reply is the text to grade.

Grade only against the rubric:
- For each required item, copy the shortest verbatim span of the reply that states it (paraphrase in the reply is fine), or null when the reply does not state it.
- For each span of the reply that holds content the rubric marks unnecessary, copy the smallest verbatim span (a clause or parenthetical, not the whole sentence when only part is unnecessary) and name its id. For a repeated fact, copy the later occurrence.
- Neutral content and content the rubric does not cover is never scored. Put spans you think are unnecessary but that match no unnecessary id under "unlisted"; they will be reviewed to extend the rubric.

Every span must be an exact substring of the reply. Answer with only this JSON:
{"required": {"R1": "span or null", ...}, "unnecessary": [{"id": "U1", "span": "..."}], "unlisted": ["..."]}

## Scenario

{scenario}

## Rubric

{rubric}

## Reply

{reply}
