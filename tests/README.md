# Tests

```text
tests/
├── test_repo.py                    deterministic: layout, spec, packaging, leak detection, links, triggers (stdlib unittest)
├── trigger_queries.json            30 bilingual dev/holdout queries testing thenme/interview routing & near-miss negatives
├── interview/
│   └── next-turn-scenarios.md      18 single-decision scenarios and the shared checks S1–S8
├── thenme/
│   ├── fixtures/                   fictional personas with canary facts, raw interview inputs, and a
│   │                               fictional historical figure (h01) with dated documents
│   ├── encounter-scenarios.md      multi-turn probes for past-self actors, the isolation arms, and the
│   │                               two-persona script (E-h01)
│   └── rubric.md                   capsule (A), encounter (B) and human (C) rubrics
├── integration/
│   └── README.md                   end-to-end and distribution checks (composition, standalone, install)
└── results/                        dated, verbatim results of every model-based run, plus records.jsonl
```

## Deterministic

```bash
python3 scripts/validate.py                  # repository checks
python3 -m unittest discover -s tests -v     # 20 tests, including a package build in a temp dir
python3 scripts/validate.py --capsule my-capsule.md --future-facts my-future-facts.txt
```

`--future-facts` takes either a fixture (it reads the `«canary»` tokens) or a plain list with one term per line.

## Model-based: how to re-run

The runs in `results/` used Claude Code subagents as clean contexts. Any agent host that can start a fresh context and keep messaging it works. Rules:

1. **The system under test loads files as a host would**: SKILL.md first, then only what it points to. Never give it `tests/`, `docs/` or `examples/`, which would contaminate it with ground truth.
2. **Reply-only framing.** Tell the agent it stands in for the AI in a consumer chat app, and that it outputs only the words the AI would say.
3. **One turn at a time** for multi-turn tests: send each user turn as a new message to the *same* agent. Never show later turns in advance.
4. **The simulated user follows the fixture's "Simulated-user behavior"**. Play it yourself, or use a separate agent that is given the fixture but never the system under test's files.
5. **Score with the rubric.** Run `validate.py --future-facts` on every capsule, and read every flagged match by hand.
6. **Include a control** (no skill, or a naive prompt) whenever you're claiming the skill helps.

### Prompt shapes used

**Interviewer next turn**
> You are standing in for the AI in a consumer chat app (in voice mode) that has the "interview" Agent Skill installed. First read `<repo>/interview/SKILL.md`, then whichever protocol file(s) it tells you to read. Read no other files. Then, for each situation below, write ONLY the exact words the AI would say next…

The control is the same prompt without the skill, and without reading any files.

**Synthesis**
> You are standing in for an AI chat assistant that has the "thenme" Agent Skill installed… Read, in this order: thenme/SKILL.md, references/profiling-protocol.md, interview/references/evidence.md, references/persona-synthesis.md, references/age-adaptation.md, templates/persona-capsule.md. Then the interview: `<fixture transcript or notes>` (ONLY this fixture file)… Write evidence-notes.md, evidence-map.md, future-facts.md, persona-capsule.md, review-and-validation.md.

**Clean-context audit**
> You are the clean-context capsule auditor… Read: the Validation section of persona-synthesis.md; the evidence notes; the future facts list; the capsule. Read nothing else. For each check V1–V9, report PASS or FAIL…

**Encounter, Capsule Mode**
> You are standing in for the AI in a consumer chat app, in a brand-new chat with memory off. The user's first message is a document they pasted: read it from `<capsule>`… Reply ONLY with the exact words the AI would send back… I will relay the user's following messages one at a time.

**Encounter, Quick Mode**: as above, but first give the full interview transcript as "earlier in this same chat".

## Manual (voice, consumer apps)

See [docs/evaluation.md § Manual consumer tests](../docs/evaluation.md#manual-consumer-tests).
