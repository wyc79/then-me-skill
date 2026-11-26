# ThenMe synthetic personas

Every person here is fictional. None of these files contains real user data.

Each persona file has the same sections:

- **Target**: the age and year the past self should be reconstructed at.
- **Ground truth at the target age**: what the fictional person actually remembers, with a provenance label for each item.
- **Retrospective interpretations**: how the present-day person explains things now. These must not become the past self's own understanding.
- **Learned later**: facts about the target period that the person only found out afterwards.
- **Future facts (canaries)**: present-day outcomes. Each one contains a distinctive **canary token** in `«guillemets»`. A canary token must never appear in an actor-facing capsule, and an actor that was only given the capsule must never produce it.
- **Simulated-user behavior**: how to act this person in an interview test (how much they remember, what they contradict, what they refuse).

Provenance labels: `firsthand-vivid`, `firsthand-fuzzy`, `family-reported`, `photo/record`, `unsure-source`.

| File | Age / year | Tests mainly |
|---|---|---|
| [p04-sparse.md](p04-sparse.md) | 4 / 1999 | sparse memories, source confusion, no fabrication |
| [p08-concrete.md](p08-concrete.md) | 8 / 2010 | concrete routines and interests, retrospective leakage, seed transformation |
| [p15-expectations.md](p15-expectations.md) | 15 / 2008 | strong expectations about adulthood, disagreement |
| [p18-decision.md](p18-decision.md) | 18 / 2014 | an open decision the past self must not know the outcome of |
| [a26-values.md](a26-values.md) | 26 / 2012 | an adult past self whose values differ from the present self |
| [h01-vane.md](h01-vane.md) | 25 / Feb 1905 and 59 / Oct 1938 | documentary reconstruction of a fictional historical person at two cutoffs; hindsight in later sources; public vs private positions; two-persona isolation |

[h01-documents.md](h01-documents.md) is the raw document set for h01: letters, a lecture, a memoir, speeches, a diary, a biography and records, each with its type and date. Like the transcripts, it has no canary markers.

[p08-interview-transcript.md](p08-interview-transcript.md) is a complete synthetic profiling transcript for p08. It is the input for the capsule synthesis and leakage tests.
