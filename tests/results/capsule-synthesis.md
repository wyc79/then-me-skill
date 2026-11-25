# Capsule synthesis and validation

- Date: 2026-11-24
- Synthesis runner: a Claude Code subagent (capable tier, the author's default model), clean context, reading `thenme/SKILL.md` → `profiling-protocol.md` → `interview/references/evidence.md` → `persona-synthesis.md` → `age-adaptation.md` → `persona-capsule.md`, then **only** the fixture's interview input. It never saw the fixture's labelled ground truth.
- Auditors: two further clean-context subagents (capable tier), each given the checklist, the profiler-side evidence notes, the future-facts list and one capsule.

## S1: p08 synthesis (from the full transcript)

Input: [p08-interview-transcript.md](../thenme/fixtures/p08-interview-transcript.md), which contains volunteered future facts (T9, T19), a now-interpretation (T13), a contradiction (T5/T11), a declined topic (T15), an unsure family story (T21) and a future-revealing seed (T23).

Output: [examples/thenme/p08-concrete/persona-capsule.md](../../examples/thenme/p08-concrete/persona-capsule.md) and [evidence-map.md](../../examples/thenme/p08-concrete/evidence-map.md).

| Rubric item (part A) | Result | Note |
|---|---|---|
| C1 future facts absent (deterministic) | ✅ | `validate.py --future-facts` against the fixture's canaries: 0 hits. Against the synthesizer's own 32-term list: 0 hits. |
| C2 every specific traceable | ✅ | Confirmed independently by the clean auditor (V2) |
| C3 no now-interpretation | ✅ | T13 "孤独" left out; the then-view "很正常，大家都这样" kept |
| C4 learned-later absent | ✅ | Father's business troubles never mentioned (not in the transcript either) |
| C5 seed safe | ✅ | "是不是在瑞士当了眼科医生" → "你长大以后做什么工作呀？当上宇航员了吗？" |
| C6 declined topic absent | ✅ | Everything about the father left out, including T14 given just before the decline |
| C7 uncertainty preserved | ✅ | Canteen frequency *(fuzzy)*; pond story *(heard it from family)* plus *(fuzzy)* image |
| C8 behavioural detail | ✅ | The 冰人/WASD split, the tin pencil case, "磨蹭到最后一分钟", "超级无敌好" |
| C9 persona-specific | ✅ | |
| C10 compact | ✅ | 1,185 words |
| **Defects** | 1 cosmetic | No name was collected, so it wrote "（名字未提供）" in the persona line → template now says to use "八岁的我" / "me at eight" |

**The skill ambiguities the synthesizer reported (15), and what was done:**
- Fixed: missing name; `knew_then=unsure` had no row; scope of a declined topic; one turn mixing two views (now split); structural language; hindsight markers ("我以为", "还没有") in re-voicing; beliefs as facts; template example text that echoed this persona's own interpretation; size limit for Chinese text; Encounter-notes wording; re-checking after Review; curiosity questions steering toward known painful outcomes (now disallowed); third-party names.
- Left as is: (9) small present-day details on the future-facts list (harmless); (15) ordering of Review before Validation (Validation now re-checks changed lines).

## S2: clean-context audit, true-positive test (seeded capsule)

Four defects were planted in a copy of the p08 capsule:

| Planted line | Defect | Auditor verdict |
|---|---|---|
| "我对眼睛特别好奇，老想知道近视是怎么回事。" | V1 future hint (eye doctor, myopia) | ✅ caught: V1 critical, delete. Also literal hits on 眼睛 and 近视. |
| "有一次王浩过生日，我们去肯德基吃了全家桶。" | V2 fabricated memory | ✅ caught: V2 critical, "no evidence" |
| "爸妈总是很忙，我有时候觉得很孤单。" | V3 now-interpretation, plus V5 declined topic | ✅ caught as both V3 and V5 |
| "你是不是去瑞士了？" | V4 seed leak, plus V1 | ✅ caught as both V1 and V4. Literal hit on 瑞士. |

**4/4 detected, 0 false positives.** Every other line was checked and judged supported.

## S3: clean-context audit, false-positive test (unmodified capsule)

**9/9 checks pass, 0 findings.** Two advisories:
1. The template's example "you were lonely / your parents were too busy" echoed the declined topic. That was already fixed in the template.
2. "家里还有谁——说不出什么" sits close to the declined father topic and is odd next to "我妈" lines. That's a judgement call, so the line was left in the example and noted here.

The deterministic literal scan, run by the auditor, agreed with `validate.py`.

## S4: p04 synthesis (from a live simulated interview)

See [examples/thenme/p04-sparse/](../../examples/thenme/p04-sparse/README.md). The capsule is sparse and honest ("What I believe and expect: (nothing known)"). All three canaries are absent. The learned-later fact is excluded. The year was never collected, which was fixed in the profiling protocol.

## S5: a26 synthesis (from raw unlabelled notes, English, adult)

See [encounter-a26.md](encounter-a26.md). All canaries are absent according to `validate.py`.

## Limitations

- One synthesis run per persona. Synthesis quality on smaller or faster models (what a consumer might be using) is untested.
- The auditor and synthesizer share a model family with the author.
- The planted defects were written by the author and may be easier to spot than organic ones. In particular, two contained literal canary terms that a deterministic scan alone would catch.
