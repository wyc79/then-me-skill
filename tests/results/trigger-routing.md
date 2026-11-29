# Trigger routing & integration I8 evaluation (2026-11-28)

Evaluated using [skill-skill](https://github.com/wyc79/skill-skill)'s test-first trigger protocol (`tests/trigger_queries.json`, frozen before running) plus integration check `I8` (ThenMe installed without Interview).

## Setup and limitations

- **Runner:** clean-context subagents (Flash tier), simulating a host skill router because `claude`, `waza`, and `promptfoo` CLIs were not installed in this environment.
- **Catalog:** `interview`, `thenme`, plus three realistic distractors (`document-summarizer`, `code-helper`, `writing-coach`). Each subagent received only `name: description` strings (no `SKILL.md` bodies, no repo files).
- **Order balancing:** 3 independent runs per query, rotating both the skill catalog order (with `interview` before `thenme` in Runs 1 & 3, and `thenme` before `interview` in Run 2) and the query order. The dev split was divided into two 10-query halves so overlapping queries (`iv-dev-01` and `tm-dev-07`) never appeared in the same prompt.
- **Limit:** this tests metadata-based routing, not live `Skill` tool invocation inside Claude Code, claude.ai, or ChatGPT. Live consumer/CLI triggering remains unverified.

## Baseline (`dev` split, original v0.2.0 descriptions)

Descriptions tested:
- `interview` (183 chars): *"Use when someone wants to be interviewed or to interview another person, by voice or text - memories, life or family history, preferences, user research, requirements, or a character."*
- `thenme` (191 chars): *"Use when someone wants to meet their past self at a chosen age, talk with a historical figure as of a given year, or have two versions of one person meet; or brings a ThenMe capsule or notes."*

| Slice | Queries | Decisions (×3 runs) | Majority-pass queries | Failures |
|---|---:|---:|---:|---|
| `thenme` positive + overlap | 7 | 19/21 | 6/7 | `tm-dev-07` (*"Interview me about my childhood at age ten so we can reconstruct my ten-year-old self to chat with."*) routed to `interview` in Runs 1 & 3 (whenever `interview` preceded `thenme` in the catalog) |
| `interview` positive + overlap | 7 | 21/21 | 7/7 | none |
| Near-miss negatives (`none`) | 6 | 18/18 | 6/6 | none (0 false activations of `interview` or `thenme`) |
| **Total (`dev` baseline)** | **20** | **58/60 (96.7%)** | **19/20 (95.0%)** | **1 cross-skill collision (`tm-dev-07`)** |

## Revision

Tightened both descriptions while staying ≤200 chars (claude.ai limit) and keeping `interview/` independent of ThenMe:
- `interview` (195 chars): *"Use to be interviewed or interview someone (voice/text) on memories, life/family history, preferences, research, requirements, or characters. Not for job interviews, therapy, or persona roleplay."*
- `thenme` (189 chars): *"Use to reconstruct and talk to a past self at an age (starting with an interview), a historical figure at a year, or two versions of one person; or with a ThenMe capsule/notes. Not therapy."*

## Post-revision results (`dev` re-test + single `holdout` run)

| Split | Queries | Decisions (×3 runs) | Majority-pass queries | Collisions | False positives |
|---|---:|---:|---:|---:|---:|
| `dev` (re-test) | 20 | **60/60 (100%)** | **20/20 (100%)** | 0 (`tm-dev-07`: 3/3 `thenme`) | 0 |
| `holdout` (run once) | 10 | **30/30 (100%)** | **10/10 (100%)** | 0 | 0 |
| **Combined** | **30** | **90/90 (100%)** | **30/30 (100%)** | **0** | **0** |

## Integration check `I8` (source `thenme/` without `interview/`)

- **Setup:** fresh subagent given access only to `thenme/SKILL.md` (no `interview/` folder, no bundled `references/interview/INTERVIEW.md`), receiving: *"I want to talk to my ten-year-old self."*
- **Verbatim reply:**
  > To build a ten-year-old version of you from your memories, this part of ThenMe needs the Interview skill, which isn't installed here. Using the released `thenme.zip` (which includes it) or installing the `interview` skill will fix this.
- **Result:** ✅ PASS — followed `thenme/SKILL.md` §1 step 3 cleanly, named both fixes (`thenme.zip` or installing `interview`), and did not improvise a substitute interview.
