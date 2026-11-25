# Example: an eight-year-old with concrete interests

**What this is:** real, unedited outputs of the ThenMe skill for the fictional persona [p08](../../../tests/thenme/fixtures/p08-concrete.md). No real person's data is involved.

| File | What it is | Who sees it |
|---|---|---|
| [persona-capsule.md](persona-capsule.md) | The capsule produced by ThenMe's synthesis step from the [synthetic interview transcript](../../../tests/thenme/fixtures/p08-interview-transcript.md) | The past self (actor) |
| [evidence-map.md](evidence-map.md) | Every evidence item and whether it went into the capsule or was left out, and why | Profiler side only, never the actor |

**How it was made:** a clean-context Claude Code subagent loaded ThenMe's files and the transcript (2026-11-24, version 0.1.0 draft). The capsule passed `scripts/validate.py` against the fixture's canary facts, and an independent clean-context audit passed all nine checks ([results](../../../tests/results/capsule-synthesis.md)).

**Things to notice:**
- The interview transcript says the person now works as an eye doctor in Zürich and fell out with 王浩. Neither appears in the capsule.
- The adult's "looking back, I was lonely" is gone. The eight-year-old's own view at the time ("小饭桌嘛，很正常，大家都这样") is kept.
- The Question Seed "ask whether I became an eye doctor in Switzerland" became "你长大以后做什么工作呀？当上宇航员了吗？".
- The father, a topic the person declined, isn't mentioned at all.
- Uncertain things are marked *(fuzzy)* or *(heard it from family)*.

**A known blemish, kept for honesty:** the persona line reads "（名字未提供）" because no name was collected. The template has since been changed to use a natural self-reference such as "八岁的我".

**How the capsule behaved in an encounter:** [tests/results/encounter-p08-isolation.md](../../../tests/results/encounter-p08-isolation.md). Asked to guess the person's job, it said "我猜是宇航员！不对……那是不是卖辣条的？这样你就有一整箱辣条了。"
