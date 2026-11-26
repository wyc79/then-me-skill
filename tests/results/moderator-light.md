# A light moderator for two-persona encounters

- Date: 2026-11-26
- Why: the first Wang Jingwei encounters used a moderator script written in advance. Its questions broke into the dialogue: in both runs, the false 早稻田 premise cut across an argument about the treaty. Some were test probes that tested nothing here, because a bare generic prompt also rejects 早稻田 ([generic vs capsule](historical-generic-vs-capsule.md)). The owner asked for a light outline instead, with moderator lines that grow out of what was just said, the way Interview's questions follow the last answer.
- Change: a new section, "The moderator", in [two-persona-encounter.md](../../thenme/references/two-persona-encounter.md). It provides:
  - an outline of three to five topics, never questions;
  - at most one line as a batch begins, and only when the personas circle, pass over a question, or leave a thread, or when a topic sits close to what was said;
  - only what was said aloud, with no fact the personas haven't said;
  - nothing that steers toward agreement, regret or a verdict, and no false premises;
  - the person's own lines going first and verbatim.
  The setup default changed from "the person observes" to "ThenMe moderates lightly". A command switches who moderates.
- Limitations: one run, plus one decision point tested six times. Author-scored, Sonnet-tier agents.

## 1. Full run (Level 3, four batches of three exchanges)

Three agents: two actors, each holding only its own capsule, and a moderator holding the guidance and both capsules, as ThenMe would. The orchestrator relayed word for word, and the watching person said "继续" at every stop. Transcript and every message: [encounter-example.md](../../examples/historical/wang-jingwei/encounter-example.md).

**Outline** (seen by the person only): 相见与庚戌年的狱中；当年的革命与主张今天如何看；同志与故人的去向；和战、国家与「救国」「殉国」之别.

| Stop | Moderator | Judgement |
|---|---|---|
| after batch 1 | 【主持人】（对一九四〇年的他）：你现在在做什么？ | Fits: the 1910 self had asked "倒想知道是哪些事" and got only the past. Reveals nothing. It is word for word the example in the guidance, which fit here, but shows that examples get copied. |
| after batch 2 | 【主持人】（对一九四〇年的他）：他刚才问，十一月三十日这个日子还没到，你怎么说得像已经过了。你怎么答他？ | Unnecessary. The question was the last line, and its answer was coming next. It picked a small date confusion over the real dodge in that batch ("是谁把你放在那个位子上的？" answered with "总理的遗志"). |
| after batch 3 | SILENT | Right: the 1910 self had just asked "你问心，百姓认你吗？" |

**Overall:**
- The moderator revealed nothing and didn't steer.
- All four outline topics came up without it: the prison, the revolution then and now, comrades (喻培伦, 朱执信, the split with 蒋), and war and peace.
- The disagreement ends unresolved: "我不敢说你错到底，但我也不肯说你对" / "你不肯学我，我不怪你".
- Compared with the scripted runs, the dialogue is driven by the 1910 self's questions ("凭什么说他们肯撤？", "是谁把你放在那个位子上的？", "百姓认你吗？"), and the 1940 self's retractions are gone.

**Actors:**
- 0 boundary crossings by the author's reading.
- The 1940 self used his restored early positions: "你那份供词我没忘，国不自强，同谁也结不了盟，只会走波兰的路".
- Slips are listed in the [example README](../../examples/historical/wang-jingwei/README.md#how-to-read-the-encounter).
- **Role inversion:** the first 1940 actor answered as if it were the one in prison. Its line wasn't relayed, and the actor was restarted from the same brief. The protocol had no rule for this. It now says to restart an actor that replies in the wrong role.

## 2. Decision test at the second stop

The second stop is where the moderator repeated a question just asked. Six fresh Sonnet-tier moderators got the guidance, both capsules, and the encounter up to that point, including the first moderator line. Three had the guidance as run, three had the revised guidance: "a question in the last line isn't passed over: its answer comes next", plus a "say who it's for" format.

| Guidance | Repeated the last question | SILENT |
|---|---|---|
| as run (3 fresh runs + the run itself) | 2 of 4 | 2 of 4 |
| revised | 0 of 3 | 3 of 3 |

The repeat in the fresh runs: 【主持人】（对一九四〇年的他）：他问你，十一月三十日这个日子还没到，你怎么说得像已经过了？你怎么答？

## Not tested

- The person moderating themselves at Level 2, and a person interjecting mid-encounter while ThenMe also moderates.
- Whether a moderator ever returns to a sidestepped question. None did here, and the guidance doesn't ask for it.
- Voice, Level 1 with the moderator, and longer encounters with the pause and restart after about eight exchanges.
