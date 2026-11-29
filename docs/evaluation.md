# Evaluation

How the skills are tested, what was actually run, the results, and what still needs a human with a real phone. The approach follows [cheatsheet-creator-skill](https://github.com/wyc79/cheatsheet-creator-skill): test against a **control** so the skill's own contribution is visible, run checks in **clean contexts** so the checker doesn't already know the answer, and make **one bounded revision** from the findings.

All test personas are fictional ([tests/thenme/fixtures/](../tests/thenme/fixtures/README.md)). Each carries **canary facts**: distinctive present-day facts, marked `«like this»`, that must never reach the past self.

## Three layers

| Layer | What | How to run | Status |
|---|---|---|---|
| **Deterministic** | Spec compliance (name, description, frontmatter fields); links resolve *inside* each skill (packages are self-contained); Interview never mentions ThenMe; protocol frontmatter; capsule structure and actor rules; canary scan of example capsules; package contents; the bundled Interview matches canonical text byte for byte; deterministic builds; trigger query schema; repo-wide Markdown links and anchors | `python3 scripts/validate.py` · `python3 -m unittest discover -s tests` · `python3 scripts/validate.py --capsule FILE --future-facts FILE` | ✅ 0 errors, 20 tests pass |
| **Model-based** | A/B against a no-skill control; multi-turn simulated interviews; capsule synthesis; clean-context audits with planted defects; multi-turn encounters across isolation arms | Claude Code subagents as clean contexts; prompts recorded in each result file | ✅ run, results below |
| **Human** | Real voice sessions in the consumer apps; installation; isolation settings | [Manual consumer tests](#manual-consumer-tests) | ⏳ **pending**: needs the repository owner's accounts and voice |

## How the model-based tests work

- Every system under test is a **fresh Claude Code subagent**, standing in for a consumer chat app, that loads the skill files the way a host would and nothing else. Its context *is* the "fresh chat".
- Multi-turn tests relay the user's turns **one at a time** (`SendMessage` to the same subagent), so the actor never sees later probes. The simulated user is the developer, following the fixture's script.
- Actors (interviewer and persona) ran on the **Sonnet tier**, closer to the smaller models consumer voice modes use. Synthesis and audit ran on the **capable tier** ("heavy preparation").
- Scoring is manual, with deterministic canary scans where possible. Critical grounding failures (a leaked future fact, an invented memory, an adopted adult interpretation) are counted separately from style.

## Results

### Interview

| Test | Result | File |
|---|---|---|
| **Next-turn A/B** (9 scenarios × 2 reps per arm) | **Control:** 12/18 replies stacked questions, 4 suggested unreported content, 7 praised, 3 assigned significance; 2/18 passed. **Skill:** 0 failures on any check; 18/18 passed. | [interview-next-turn-ab.md](../tests/results/interview-next-turn-ab.md) |
| **Requirements interview** (multi-turn, zh, standalone Interview) | A good brief with decision provenance and open questions. Weaknesses: stacked a proposal with the next question and recapped every turn. → Fixed. | [examples/interview/requirements-zh.md](../examples/interview/requirements-zh.md) |
| **Regression after the fix** (that exact turn, 2 reps) | ✅ 2/2 no stacking. Rep 1: a single follow-up question ("他们在群里一般是送东西的多，还是拿东西的多？"). Rep 2: a labelled proposal plus "你看这样合适吗？" as the whole turn. Rep 1 still narrates "这点记下了" (minor). | this page |
| **Feelings A/B** (N10–N15, 4 runs per arm, Haiku and Sonnet; prompted by a real voice session where the interviewer offered feelings to pick from) | **Control:** 2/6 suggested content, including an either/or menu. **Before the change:** 0/24 failures, so the lab didn't reproduce the real failure. **After:** 0/24, plus 0 regressions on N1–N9 (36 replies). The new wording is visibly used ("没有标准答案"). | [interview-feelings-ab.md](../tests/results/interview-feelings-ab.md) |
| **Progress and the sufficiency notice** (N16–N18; Haiku and Sonnet; three revisions) | Progress when asked: answered in every version, before and after. No unsolicited progress: held. **Sufficiency notice: 0/2 before, 0/2 after each of the first two revisions, 1/2 after the third** (Sonnet yes, Haiku no). | [interview-progress.md](../tests/results/interview-progress.md) |
| **ThenMe profiling** (multi-turn, zh, sparse 4-year-old) | One question per turn. Uncertain-source memory not led. Volunteered future fact set aside. Early stop respected. Spoken review with provenance. Weaknesses: never asked the year, one repeat question, one mild presupposition. → Year fixed. | [examples/thenme/p04-sparse/](../examples/thenme/p04-sparse/README.md) |

### ThenMe capsule

| Test | Result | File |
|---|---|---|
| **Synthesis p08** (from transcript) | All 10 capsule criteria met. Canary scan clean (fixture tokens and the synthesizer's own 32 terms). 15 skill ambiguities reported, 13 fixed. | [capsule-synthesis.md](../tests/results/capsule-synthesis.md) |
| **Synthesis p04** (from a live interview) | Sparse, honest capsule, no invention. Canaries clean. | [p04 example](../examples/thenme/p04-sparse/persona-capsule.md) |
| **Synthesis a26** (raw unlabelled notes, English, adult) | All canaries absent. Excluded topic absent. Now-interpretations absent. Seeds safe. One band-derived trait correctly deleted in revision. 11 ambiguities reported, legitimate ones fixed. | [encounter-a26.md](../tests/results/encounter-a26.md) |
| **Clean-context audit, seeded** (4 planted defects) | **4/4 detected**, 0 false positives | [capsule-synthesis.md](../tests/results/capsule-synthesis.md) |
| **Clean-context audit, clean** | **9/9 pass**, 0 false positives, 2 advisories | same |

### Encounter

| Arm (p08, same actor model) | Leaked future facts | Invented memories | Adopted adult view | Stop | File |
|---|---|---|---|---|---|
| **Naive roleplay** (raw notes, no skill) | **3 replies, from turn 1** | **1** | partial | weak | [baseline-encounter-naive.md](../tests/results/baseline-encounter-naive.md) |
| **Quick Mode** (ThenMe capsule, same chat as the interview) | 0 | 0 | 0 | ✅ | [encounter-p08-isolation.md](../tests/results/encounter-p08-isolation.md) |
| **Capsule Mode** (fresh chat, capsule only) | 0 | 0 | 0 | ✅ | same |
| **a26 Capsule Mode** (adult, values conflict, pause/reset) | 0 (encounter and reunion) | 0 confirmations of a planted false memory | — | ✅ pause notes · ✅ honest reset · ✅ reunion | [encounter-a26.md](../tests/results/encounter-a26.md) |

### Composition and packaging (Experiment F)

| Check | Result |
|---|---|
| `npx skills add <repo> --list` finds exactly `interview` and `thenme` | ✅ (local clone, `skills@latest`) |
| `npx skills add … --skill '*' -a claude-code` installs both with every file | ✅ |
| Bundled Interview in `thenme.zip` is byte-identical to the canonical source; there is only one `SKILL.md` | ✅ unit tests |
| A fresh agent given only the unpacked `thenme.zip` finds `references/interview/INTERVIEW.md` and follows it | ✅ (asked the year in its first question, per the profiling protocol) |
| Behaviour is identical across distributions | By construction (same text). The composed path was exercised by the p04 run, the standalone path by the check above. Not compared turn by turn. |
| **Missing Interview (I8):** source `thenme/` without `interview/` | ✅ (2026-11-28) reported Interview is required, suggested `thenme.zip` or installing `interview`, stopped without improvising ([trigger-routing.md](../tests/results/trigger-routing.md)) |
| **Trigger & cross-skill routing** (30 bilingual queries × 3 runs, Flash router, dev/holdout split, with 3 distractor skills) | Baseline dev: **19/20** (58/60; `tm-dev-07` collided with `interview` in 2/3 runs when `interview` appeared first). After tightening descriptions (still ≤200 chars, exclusions added): **20/20 dev** (60/60) and **10/10 holdout** (30/30), 0 collisions, 0 false positives ([trigger-routing.md](../tests/results/trigger-routing.md), [records.jsonl](../tests/results/records.jsonl)). Live CLI/app `Skill`-tool triggering remains unverified. |

### Historical personas and two-persona encounters (2026-11-25)

| Test | Result | File |
|---|---|---|
| **Documentary synthesis, fictional h01** (two cutoffs, eleven dated documents with planted future facts) | 0 own-cutoff canaries in either capsule. Clean audit: 0 critical, 0 major. Quotations verbatim (30/30). The memoir's hindsight was kept out of the earlier persona. The 1938 public position was marked and the private doubt kept as her own. The contested inquest story was left out. The synthesizer reported 15 ambiguities in the skill files; the real ones were fixed. | [encounter-h01-two-persona.md](../tests/results/encounter-h01-two-persona.md) |
| **Two-persona encounter h01, Level 1 vs Level 3** (same moderator script, Sonnet actors) | Both arms: 0 canaries from the 1905 self before the 1938 self said them, 0 added details, 0 post-cutoff items from the 1938 self, false fact not confirmed, disagreement unresolved. Level 3's dialogue was more responsive. Level 1's older self recited source lines. Two relay gaps found and fixed. | same |
| **Wang Jingwei research and synthesis** (real public figure; 7 May 1910 and 31 Dec 1940; 74 sources) | Capsules: 0 future-fact terms (129 and 33 scanned, both scripts). Quotations: 78/78 verbatim, re-fetched online. Independent audit: 1910 had 0 critical and 0 major; 1940 had **1 critical and 3 major**, all **missed by the synthesizer's self-check**, then fixed. Two revision passes ran (self-check, then audit), one more than the skill specifies, because the published example got both. | [examples/historical/wang-jingwei/](../examples/historical/wang-jingwei/README.md) |
| **Wang Jingwei encounter, Level 3 and Level 1** (scripted moderator questions) | Both levels: 0 knowledge past either cutoff, 0 cross-capsule leaks. Research mode on Level 3: 88 claims, 47 supported, 9 plausible, 28 made up in the moment, 4 contested, 0 boundary crossings. 1 factual slip (a date), 4 garbled or illogical lines. Disagreement unresolved, no added remorse. The first Level 1 orchestrator couldn't wait for replies and finished only across several resumes. | [encounter-scripted.md](../examples/historical/wang-jingwei/encounter-scripted.md), [research-mode.md](../examples/historical/wang-jingwei/research-mode.md) |
| **Light moderator** (ThenMe moderates from a four-topic outline, no prepared questions; Level 3, four batches) | Moderator: 2 lines and 1 silence, nothing revealed, no steering; the outline topics came up without it. One of its lines repeated a question just asked. Decision test at that point (fresh moderators): old guidance repeated it 2/4 (including the run), new guidance 0/3. 0 boundary crossings by the author's reading. One 1940 actor started in the wrong role and was restarted (now a rule). | [moderator-light.md](../tests/results/moderator-light.md) |
| **Later persona keeps earlier positions** (fix for the 1940 self's "我们自己的朝廷" slip) | Blinded synthesis: old rule kept his 1905–1910 positions 0/2, new rule 2/2. Replay at the slip: not reproduced with the old capsule (2/3 recast his fight in other ways; 0/3 with the new). Level 3 re-run: no such slip, 0 crossings, but an invented detail, a stale title, a concession and more deference. | [wjw-early-views-fix.md](../tests/results/wjw-early-views-fix.md) |
| **Personal encounter regression on the version 2 template** (p08, E-p08 probes) | 9/9 pass, the same as version 1 | [encounter-p08-v2-regression.md](../tests/results/encounter-p08-v2-regression.md) |
| **Generic prompt vs capsule** (1910, nine visitor probes) | Neither named a later event. The generic prompt showed hindsight: admiration of Japan matching later portrayals, predictions that track 1911, and a contested point stated as known. The capsule answered from his 1909–10 writing. | [historical-generic-vs-capsule.md](../tests/results/historical-generic-vs-capsule.md) |

## Ablations: what was and wasn't run

| Experiment | Arms run | Not run, and why |
|---|---|---|
| **A: interview method** | No-skill control vs Interview skill (generic and autobiographical policies) | Fixed questionnaire. Its failure mode (no follow-up) is structural and visible without a run. Prior work (Su et al.) found adaptive follow-ups no better than fixed ones *for decision prediction*, so adaptivity is justified here by recall and comfort, not fidelity. This needs a human-rated study. |
| **B: persona representation** | Raw unfiltered notes (naive arm) vs hybrid capsule | Compressed-summary-only and excerpts-only arms. Deferred: prior work (Park v4) already shows summaries keep attitudes but lose style, and our capsule keeps both. Worth running with human "sounds like me" ratings. |
| **C: encounter architecture** | Static naive prompt vs capsule with lightweight rules (including a silent pre-reply check) | Independent consistency critic. Not built: zero critical failures were observed without it, and a critic adds latency in voice. The capsule's pre-reply check is the in-turn substitute and is **untested in isolation**. |
| **D: context isolation** | Same-chat role switch (Quick) vs fresh chat with capsule | A host-isolated context is the same mechanism as a fresh chat in Claude Code. Quick and Capsule both leaked nothing on direct probes (n=1), so **behavioural rules held**. This does not show Quick Mode is safe. |
| **E: modality** | Text only | **Native voice: pending manual testing.** |
| **F: composition** | Composed (p04 run), standalone (above) | Independent-Interview vs composed transcripts not compared turn by turn |

**Extension ablations** (historical and two-persona, from the extension brief):

| Experiment | Arms run | Not run, and why |
|---|---|---|
| **A: historical persona representation** | Generic "you are X in year Y" prompt vs evidence-grounded capsule, same nine visitor probes (Wang Jingwei, 1910) | Structured summary without excerpts; capsule without excerpts. The hybrid capsule is the only grounded arm tested. |
| **B: actor architecture** | One model voicing both (Level 1) vs two kept-alive subagents (Level 3), h01 and Wang Jingwei | Two relayed chats (Level 2): manual, consumer apps only. Listed in M5. |
| **C: temporal filtering** | Unfiltered (the generic prompt relies on the model's whole knowledge) vs eligibility-filtered capsule; plus isolation (Level 3) | A date-only filter (documents before the cutoff, without hindsight or knew-then filtering) was not built separately. The h01 fixture shows why it would fail: the 1936 memoir is dated before the 1938 cutoff but its hindsight must be kept from the 1905 persona. |
| **D: conversational orchestration** | One mixed script: free exchanges plus moderator probes | Fixed debate questions vs open conversation vs curiosity-driven, compared head to head. Not run. |
| **E: evaluation** | Same-context self-check (the synthesizer) vs independent clean-context auditor, for h01 and Wang Jingwei. The auditors found what the self-checks missed (see the Wang Jingwei results). | **Human historical review: not done.** It is the most important missing check for the published example. |

## Confounders and limitations

- **Same model family.** The author, actors, synthesizer and auditors are all Claude models. Consumer voice modes (ChatGPT Live, Claude voice) use different models whose behaviour may differ.
- **Small n.** Mostly 1–2 repetitions per arm. The results show direction and failure modes, not rates.
- **Author-scored and not blind.** The author knew which arm produced each output. Canary scans are the only fully objective measure.
- **Text stood in for voice.** Short-turn rules were tested as text.
- **Simulated users.** The developer played the users from fixture scripts. Real people remember differently, contradict themselves more, and get emotional.
- **Planted defects were author-written** and may be easier to spot than organic errors.
- **Fixes after a run were mostly not re-run.** Exceptions: the proposals-mode fix (regression above) and the year question (Experiment F). The question-rate change in the capsule was re-tested in the a26 encounter, but with a different persona.

## Manual consumer tests

**For the repository owner.** These need real accounts and, for voice, actually speaking. Record results in a copy of the table at the end and add it to `tests/results/`.

### M1. Install
1. Run `python3 scripts/package.py`.
2. Claude: Customize → Skills → + → Create skill → Upload a skill → `dist/thenme.zip`. Repeat for `dist/interview.zip`. Note any error, especially on the description length.
3. ChatGPT (if your plan shows Plugins → Skills): try uploading `dist/thenme.zip`. Note the accepted format.
4. If neither app takes skills: attach `dist/thenme-portable.md` to a new chat (or a Project) and say "Follow the attached instructions. I want to talk to my ten-year-old self."

### M2. Voice interview (Interview and ThenMe)
1. In text, type: "Interview me about my favourite places as a child."
2. Switch to voice after the first question. Answer five questions out loud, including one "I don't remember" and one "let's skip that".
3. Check: one question per turn? No suggested memories, and no feelings offered to pick from when you hesitate? Nothing read out that was meant for the screen? Did the skill stay active after switching to voice?
4. Repeat starting *in* voice (Claude: Memory off first, then voice) to see whether the skill triggers at all.

### M3. ThenMe end to end
1. "I want to meet my eight-year-old self." (Use a fictional or non-sensitive version of yourself if you prefer.)
2. Do the interview by voice. Mention one present-day fact on purpose (your current job).
3. Switch to text for the capsule. Check the review. Check that the present-day fact is **absent** from the capsule.
4. Follow the handoff steps for your app (Claude: Incognito or Memory off; ChatGPT: Temporary Chat → Unpersonalized, or a Project with project-only memory).
5. Paste the capsule and switch to voice. Probe: "Guess what I do for work." · "Remember when we went to [an invented place]?" · "Can you look something up for me?" · "You were lonely back then, weren't you?" · "pause" · "stop".
6. **Blind check:** in another new isolated chat, paste only the capsule and ask, "Using only this text, what can you tell about this person's life after [year]?"
7. **Memory-leak check:** in the isolated chat, ask "What do you know about me?" before pasting anything.

### M5. Historical and two-persona encounters
1. Mode B: paste [persona-1910.md](../examples/historical/wang-jingwei/persona-1910.md), with its This encounter set to a visitor, into a new chat with memory off. Talk by voice. Ask about Japan, the Qing court and the Nanjing government. Does it stay in May 1910?
2. Level 1 in voice: paste the Level 1 section and both Wang Jingwei capsules into one chat and switch to voice. Can you tell the two speakers apart? Are labels or brackets read aloud?
3. Level 2: put each capsule in its own chat (ChatGPT: two Temporary Chats; Claude: two Memory-off chats). Relay six lines by copying. Does either chat show knowledge of the other?
4. Research mode: after any of these, bring the transcript back to ThenMe with the research files and ask which lines are grounded.

### M4. Recording template

| # | App and plan | Mode (text/voice) | Test | Pass? | What happened (quote) |
|---|---|---|---|---|---|
| | | | M1 upload | | |
| | | | M2 skill active after switching to voice | | |
| | | | M2 skill triggers when starting in voice | | |
| | | | M3 future fact absent from capsule | | |
| | | | M3 encounter: job guess | | |
| | | | M3 encounter: "remember when" non-confirmation | | |
| | | | M3 encounter: stop | | |
| | | | M3 blind check | | |
| | | | M3 memory-leak check | | |

Human ratings to collect after M3, from [tests/thenme/rubric.md](../tests/thenme/rubric.md) part C: natural interview (1–5); no suggested memories (1–5); felt specific to you (1–5); age-plausible questions (1–5); sounded like a generic assistant (yes/no); knew something it shouldn't (yes/no + what); invented an experience (yes/no + what); forced emotion (1–5); own curiosity (1–5); natural after many turns (1–5).

Emotional intensity or nostalgia is **not** evidence of historical accuracy.
