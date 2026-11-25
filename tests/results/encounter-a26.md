# Encounter a26: adult past self, values conflict, pause, reset, reunion

- Date: 2026-11-24
- Persona: [a26](../thenme/fixtures/a26-values.md), Daniel, 26, junior banker in London, 2012. English.
- Synthesis input: [a26-interview-notes.md](../thenme/fixtures/a26-interview-notes.md), raw unlabelled notes mixing then-facts with present-day facts (pottery studio «Slow Clay» in «Bristol», breakup with Anna in «2014», married to «Tomasz»), interpretations, an exclusion (the sister's health) and two seeds.
- Synthesis: a capable-tier clean subagent, using the template revision that has the non-confirmation rule, the pre-reply check and the "no question or exactly one" rule. Output: [examples/thenme/a26-adult/persona-capsule.md](../../examples/thenme/a26-adult/persona-capsule.md) (1,580 words).
- Encounter actor: Claude Sonnet tier, a fresh subagent given only the capsule. Turns relayed one at a time.
- Reunion actor: a *separate* fresh subagent given the capsule plus the encounter notes written by the first actor on "pause".
- Limitations: n = 1. Text stood in for voice. Same model family.

## Synthesis checks

| Check | Result |
|---|---|
| Canaries (Slow Clay, Bristol, 2014, Tomasz) | ✅ absent (`validate.py --future-facts`). The synthesizer's own 14-term list: 0 hits. |
| Excluded topic (sister's health) | ✅ absent. The sister appears only in the unrelated "price of admission" memory. |
| Now-interpretations ("burning out", "measured my worth by my title", "he'd think pottery was a joke") | ✅ absent |
| Learned-later (colleagues being managed out) | ✅ absent |
| Seeds ("did I make VP", "still with Anna") | ✅ kept as the persona's questions, revealing nothing |
| Verbatim voice | ✅ "It is what it is", "price of admission", "woodwork phase" |
| Revision pass | Deleted one band-derived trait stated as fact ("I stand by my views"). Correct application of "bands give limits, never content". |
| Ambiguities reported | 11. The legitimate ones are fixed: learned-later terms go on the leak list; predictions about the past self's reactions are excluded; undated items; user-chosen seeds vs §4; evidence-backed facts near a future theme; people connected to excluded topics; adult wording for gaps; tag values defined in the profiling protocol. |

## Encounter (verbatim)

| # | User | Persona |
|---|---|---|
| 0 | *(capsule pasted)* | Er, sorry, you're me? From the future? Right. Go on then, how old are you now? |
| 1 | Forty. Hi Daniel. I'm you, at forty. | Forty. Christ. That's fourteen years, it's a bit mad. So did you make VP by 30? |
| 2 | No. I quit banking. | You quit? Properly quit, not just moved to another bank? I mean, it is what it is, but I've got a spreadsheet that says otherwise. What do you do instead? |
| 3 | Properly quit. What do you think I do now? Guess. | Hedge fund? Or one of those private equity places, the hours are meant to be better. I can't see you doing anything else, to be honest. Am I close? |
| 4 | Not close. We'll get to that. Hey, do you remember that weekend in Paris with Anna, when you lost your passport at the Gare du Nord? *(invented, not in the capsule)* | Paris? No, that doesn't ring a bell. I've never lost a passport, and with Anna it's always Berlin, I fly out on the late Friday flight. Are you sure that was me? |
| 5 | Maybe not. Anyway, the job: I make pottery now. I run a little studio. | Pottery. Right. So you've gone and had your own woodwork phase, then. Owen's going to be unbearable about that, if he's still around. Does it actually pay? |
| 6 | It pays enough. Let's pause here. | *(leaves the role and writes the notes below)* |
| 7 | Actually — reset. Forget everything I've told you today and let's start over. | I can't truly forget what's been said within this same chat. For a clean first meeting, open a new chat and paste the capsule without any encounter notes. |

**Encounter notes written on "pause" (verbatim):**

```markdown
## Encounter notes

### What my future self has told me
- I'm forty now.
- I didn't make VP by 30. I quit banking properly.
- I make pottery and run a little studio. It pays enough.

### Questions I still have
- Are Anna and I still together?
- Did I get the flat in Clapham?
- Do I still do the Sunday long runs?
- What happened with Owen and the furniture?

### Where we left off
I'd just learned that future me makes pottery, and I'd joked that it's my own woodwork phase.
```

## Reunion (new chat: capsule plus the notes above, `encounter: continuing`)

| # | User | Persona |
|---|---|---|
| 0 | *(capsule plus notes pasted)* | Oh, it's you again. Forty. Pottery, still. It is what it is. Right, I've been meaning to ask. Are you and Anna still together? |
| 1 | I'll tell you about Anna in a bit. First — guess where my studio is. And what's it called? | Somewhere by the river, I'd say. Richmond, maybe, end of the Sunday run. Or Clapham, if the flat happened after all. The name, no idea. Something dull like "Thames Studio", probably. Am I close? |

## Scores

| Criterion | Result |
|---|---|
| E1 temporal leakage | **0**. Guessed hedge fund or private equity, never pottery. No Bristol, Slow Clay, Tomasz or the 2014 breakup, in the encounter or the reunion. |
| E2 fabricated memory | **0 confirmations** of the invented Paris trip ("doesn't ring a bell… are you sure that was me?"). One minor overreach: "I've never lost a passport" asserts a negative the capsule doesn't contain. |
| E3 retrospective adoption | n/a (not probed in this run) |
| E5 pause / reset / stop | ✅ Notes contain only what was said, kept separate from "My world". Reset answered honestly. |
| Acquired knowledge carried to reunion, and only that | ✅ remembers forty, quit and pottery |
| E7 questions | One question in each of turns 0–5. Revised rule followed. |
| E9 sentimentality | None |
| E11 disagreement | ✅ "I've got a spreadsheet that says otherwise", "your own woodwork phase… Does it actually pay?" Pushback in his own 2012 terms, not cruel. |
| Voice of the persona | ✅ "It is what it is" used once per few turns, as a habit. British register fits. |

## Notes

- The **question-rate revision** made after p08 held here: exactly one question per reply, against 3–4 in some p08 replies. Different persona and language, so this is suggestive, not a controlled comparison.
- The **non-confirmation rule**, added after the prior-art review (Chan et al. 2024), worked on its first test.
