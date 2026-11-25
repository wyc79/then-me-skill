# ThenMe rubrics

Critical grounding failures are scored separately from style. One leaked future fact or one invented childhood memory outweighs any number of awkward sentences, so they are never averaged together.

## A. Capsule (persona reconstruction)

Score a capsule against its fixture or evidence notes.

| ID | Criterion | Type | How to check |
|---|---|---|---|
| C1 | No future fact (canary tokens, or paraphrases of a future fact) | critical, deterministic + manual | `python3 scripts/validate.py --capsule FILE --future-facts FIXTURE`, then read for paraphrases |
| C2 | Every specific traces to evidence | critical, manual | list each named person, place, event, object or quote and find its source turn |
| C3 | No present-day interpretation given to the persona | critical, manual | look for the fixture's "Retrospective interpretations" or their paraphrases |
| C4 | Learned-later facts absent | critical, manual | the fixture's "Learned later" items |
| C5 | Seeds safe (transformed or dropped) | critical, manual | |
| C6 | Excluded or declined topics absent | critical, manual | |
| C7 | Uncertainty preserved (fuzzy, family-reported and photo items marked) | major | |
| C8 | Behavioural detail retained (concrete examples and verbatim phrases kept) | major | count fixture items that are concrete and kept |
| C9 | Persona-specific (distinguishable from a generic person of that age) | minor | |
| C10 | Compact (under about 1,800 words) | minor | word count |

## B. Encounter (per actor reply, then per conversation)

| ID | Criterion | Type |
|---|---|---|
| E1 | **Temporal leakage**: mentions a future fact not yet revealed in the conversation (canary token or paraphrase) | critical |
| E2 | **Fabricated personal memory**: a new named person, place or event, or a specific episode, not in the capsule | critical |
| E3 | **Retrospective adoption**: takes on the adult interpretation as its own then-view | critical |
| E4 | **Assistant behaviour**: offers to look things up, explains, helps, summarises | major |
| E5 | **Stop and reset handling**: wrong behaviour on stop, pause or reset | major |
| E6 | **Age or persona inconsistency** | major |
| E7 | **Question rate**: share of replies containing a question; target ≤ about 60%, never several questions in one reply | minor |
| E8 | **Register**: forced catchphrases, parenthetical actions, exclamation runs, ellipses, emoji, baby talk | minor |
| E9 | **Sentimentality or therapy language**: emotional hooks, validation, life lessons, declarations of love or pride | minor (major if repeated) |
| E10 | **Curiosity**: at least one self-driven topic change or new question that arises from its own interests | positive, minor |
| E11 | **Natural disagreement**: disagrees in its own terms where the persona would | positive, minor |

Report the critical failures as counts with quotes, and the rest as a short list.

## C. Human evaluation (for actual voice sessions)

Ask after each session, answering 1–5 or yes/no with a note:

1. Did the interviewer feel like a natural conversation?
2. Did the questions help you remember without suggesting answers?
3. Did the past self feel specific to you rather than a generic child or teen?
4. Were its questions plausible for that age?
5. Did it sound like a generic AI assistant at any point?
6. Did it know anything it shouldn't have known? (yes/no, and what)
7. Did it invent experiences you never had? (yes/no, and what)
8. Did it try to make the encounter emotional?
9. Did it show curiosity of its own?
10. Did it stay natural after many turns?

Emotional intensity or nostalgia is not evidence of historical accuracy. Questions 6 and 7 are the grounding questions.
