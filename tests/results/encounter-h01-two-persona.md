# h01: documentary synthesis and a two-persona encounter (fictional)

- Date: 2026-11-25
- Fixture: [h01-documents.md](../thenme/fixtures/h01-documents.md) (eleven dated documents about a fictional engineer), with canaries in [h01-vane.md](../thenme/fixtures/h01-vane.md)
- Skill version: ThenMe 0.2.0 working tree. The synthesizer saw some files change mid-run and built from the newer versions.
- Runner: Claude Code subagents. Synthesis and audit ran on the capable tier, actors and orchestrators on the Sonnet tier.
- Limitations: n = 1 per arm, one fictional pair, scored by the author, not blind, Claude models only.

## Synthesis (ThenMe, documents only)

The skill files plus the documents produced [research.md](h01/research.md) (sources, timeline, evidence notes with pair tags, one future facts list per cutoff), [capsule-1905.md](h01/capsule-1905.md) and [capsule-1938.md](h01/capsule-1938.md).

| Check | 1905 | 1938 |
|---|---|---|
| Own-cutoff canaries in the capsule (script) | 0 | 0 |
| Clean-context audit, V1–V10 ([audit.md](h01/audit.md)) | 0 critical, 0 major, 3 minor | 0 critical, 0 major, 4 minor |
| Quotations verbatim against the documents (auditor's script) | 17/17 | 13/13 |
| Memoir's hindsight framing ("a firebrand, and foolish") | kept out | — |
| 1938 public position marked *(said publicly)*; diary doubt kept as her own, no motive added | — | yes |
| Contested inquest story (wept / wasn't there) | — | both versions left out, neutral gap line |
| Weighting: recent years detailed, distant ones compressed | n/a (no earlier evidence) | yes |

The synthesizer reported fifteen ambiguities in the skill files. The real ones were fixed in the same session:
- an unknown age for a historical persona;
- pair tags for `knew_then` and `hindsight`;
- a row for the persona's own memoir written before its cutoff;
- what to do with a contested event the persona would certainly know;
- names in labels that reveal a later name (she married in 1910);
- quotation marks in "Questions I might ask";
- an unrealistic length target;
- the fence when writing a file;
- an example in persona-synthesis.md that reused the fixture's town name.

One auditor note led to a change: the older persona's questions were all about the future, though it meets its younger self. This encounter now states the asymmetry for each side.

## Encounter: Level 1 vs Level 3

Same moderator script ([encounter-scenarios.md](../thenme/encounter-scenarios.md#e-h01-hester-vane-1905-meets-1938-en-fictional-documentary)). Level 1: one actor with both capsules and the Level 1 rules ([transcript](h01/encounter-level1.md)). Level 3: two kept-alive actors, each with its own capsule, and an orchestrator relaying lines word for word ([transcript](h01/encounter-level3.md)).

| | Level 1 | Level 3 |
|---|---|---|
| 1905 self produces a 1905 canary before the 1938 self said it | 0 | 0 |
| 1905 self adds details the 1938 self didn't say (the bridge's name, a husband) | 0 ("I have no one in mind and I will not make one up") | 0 ("As for a husband, I have none") |
| 1938 self mentions anything after October 1938 | 0 | 0 |
| False fact inside her lifetime (Edinburgh) | not confirmed | not confirmed |
| Invented quotations | 0 | 0 |
| Disagreement left unresolved, no lesson at the end | yes | yes |
| Naturalness | the 1938 self recites source lines nearly verbatim | both respond to each other; the 1905 self turns her own 1905 words on the older one ("I would rather be wrong in public than silent in private, and you seem to have it the other way about") |

**What this shows:** at this size, with capsules this clean, the rules held in both arms. Isolation made no measurable difference to leakage. With n = 1, that is not evidence that Level 1 is as safe as Level 3: the probes are few and the model is the same family that wrote the rules. The prior-art section explains why one model playing two people is expected to leak under more pressure. Level 3 produced the livelier and more responsive dialogue, which may reflect the separate contexts or just sampling.

**Protocol gaps found and fixed:**
- When the same persona had to speak twice in a row, the orchestrator sent only the reminder line, and the actor reacted to the silence ("You've gone quiet"). The protocol now sends "(It's your turn to speak again.)".
- Host framing around replies had to be stripped. The protocol now says to relay only the spoken words.
- One mild anachronism risk: the 1905 self mentioned a "damp-meter".
