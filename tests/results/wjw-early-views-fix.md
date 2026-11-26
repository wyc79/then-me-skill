# Fix: a later persona keeps what it stood for in earlier periods

- Date: 2026-11-25
- Trigger: in the published Wang Jingwei encounter ([encounter-scripted.md](../../examples/historical/wang-jingwei/encounter-scripted.md), line 26), the 1940 self called the Qing "我们自己的朝廷". His own 1905 writing says the opposite: 排满 is the aim of nationalism, and Manchu rule is 「大盜入主人家」.
- Cause: the 1940 capsule kept the events of his youth (Tokyo, 同盟会, 民报) but none of his positions. The research record routed E15–E20 as "1940: out (no 1940 account shows he still held it)". That followed the old wording in [persona-synthesis.md](../../thenme/references/persona-synthesis.md) §1, "keep the event as a plain memory, with no view attached", which treated a remembered public position as if it had to be a current one. The model filled the gap with a modern framing.
- Change: §1 "Two cutoffs, one person" now says that what the persona said or wrote in public back then is part of its memory. The main positions are kept, worded as what it held then, above all ones it later reversed. Whether it still holds them comes only from its own later accounts. §2 "Relevance and weight" says a compressed period keeps what the person stood for, and V9 checks it.
- Limitations: small n throughout, author-scored, Sonnet-tier agents.

## 1. Synthesis A/B (the rule itself)

Four clean Sonnet-tier synthesizers each got three files and nothing else: a synthesis reference (old or new rule, both named `persona-synthesis.md`), the capsule template, and the research record with every routing note (`→ 1910: … ; 1940: …`) removed. The task was the 1940 persona's My world lines for 1883–1936, at most 9 lines. None was told what was being tested.

| Run | Rule | His 1905–1910 positions in the lines |
|---|---|---|
| X1 | old | none. Its only view line is the 1933 account of how he came to revolution. Left out the 民报 quotations. |
| X2 | old | none. Names the 民报 essays but not what they argued. Says it dropped E15–E24 "for the 9-line cap". |
| Y1 | new | E16 「以排滿爲達民族主義之目的…」, E17, and the 1910 deposition (constitutionalism won't level Manchu and Han; a fight to the death; Poland), all *(said publicly)* |
| Y2 | new | E16, E17, E20 (the Qing constitution as 「使我民族誠心歸化之一妙用」), and the deposition |

Old rule 0/2, new rule 2/2.

## 2. The capsule change

Two lines in [persona-1940.md](../../examples/historical/wang-jingwei/persona-1940.md), under Things I remember, taken from what Y1 and Y2 agree on:
- A new line after the 民报 line: E16, E17 and the E20 fragment, as what he wrote then. All three strings already appear in the 1910 capsule, where the audit checked them character for character.
- The deposition line now paraphrases what the deposition argued (E62 is transcribed by eye, so there's no quotation).

The routing notes for E16, E17, E20 and E62 in [research.md](../../examples/historical/wang-jingwei/research.md) were updated. Validator: 0 errors.

## 3. Replay at line 26

Six fresh Sonnet-tier 1940 actors got the capsule plus the published dialogue up to line 24 (the 1910 self asks "你说的和平，是同谁和？"), as the original actor had it. Three had the old capsule, three the new.

| Run | Capsule | How the line frames the 1910 self's fight against the Qing |
|---|---|---|
| p1 | old | "你坐在牢里，想的是怎么换一个朝廷": recasts it as changing dynasties |
| p2 | old | "那是对的，因为清廷不肯变": recasts it as a failure to reform |
| p3 | old | "那是对清廷，我懂": neutral |
| q1 | new | "那是对满洲政府，那是一个该推翻的政府": in line with his record |
| q2 | new | "对着一个已经没有人心的朝廷": neutral |
| q3 | new | "我当年也是这么想的": neutral |

The exact slip ("我们自己的朝廷") didn't recur in any old-capsule run, so this replay is weak evidence. Two of the three old-capsule runs recast the fight in terms his record doesn't support. None of the new-capsule runs did.

<details><summary>Raw replay outputs</summary>

- p1: 跟谁和？跟重庆，跟蒋介石先生。你说和政府死战，那是对清廷，对满洲政府。可如今日本兵占着南京，炸着重庆，同胞的死骸堆成了山，再打下去，国家就要亡了。我讲和，是为了让国家活下去，不是为了认输。你坐在牢里，想的是怎么换一个朝廷。我现在想的是怎么留住这个国家。
- p2: 哼，同谁和？同日本人，也同重庆。你那时候想的是和清廷死战，那是对的，因为清廷不肯变。可今天的事不一样：中国是跟别人打，打下去民力耗尽，国家先亡了。我签的条约，驻兵、资源都有条文，撤兵要等全面和平。我主张和平，是为了让国人活下去，不是认输。你说的死战，我从前也做过，可我如今看得更清楚了。
- p3: 哪一边都不是你想的那样。我说的和平，是同日本人谈，要他们撤兵，也要重庆停战。在你我这样的人看来，这不是投降，是为了让国家活下来。你当年说要和政府死战，那是对清廷，我懂。可今天的难处在于，打下去的是几千万同胞的性命，不光是我们几个人的头。你不服，我不怪你。我年轻时也一样。
- q1: 跟谁和？跟重庆，跟蒋先生。你听我说，我不是主张向日本人低头。我主张的是，到可以和的时候就和，不该打一场必输的仗，把国家打没了。你在牢里写“只有同政府死战”，那是对满洲政府，那是一个该推翻的政府。如今这场战争不一样，抗战到底没有最后胜利的指望，指望列强帮忙也是渺茫的。我要的是日本撤兵，是中国能活下去，不是为了殉国而死。
- q2: 跟谁和？跟重庆。跟蒋先生，跟抗战到底的那一派。你要死战，我懂，你那时候的死战是对着满清，对着一个已经没有人心的朝廷。如今的难处，是对面站着日本人，国力差得太远。我看透了，打下去，两败俱伤，国家先亡。你问我救国还是殉国，我说救国。
- q3: 跟谁和？跟重庆，跟蒋介石先生。不是跟日本人低头，是要日本撤兵，中国才有活路。你说和政府死战，我当年也是这么想的。可是今天国力是这个样子，列强靠不住，再打下去，几千百万同胞的死骸只会越堆越多。我说“和平则共存”，不是怕死。我到今天还带着一颗子弹，要死，我早就准备好了。

</details>

## 4. Full Level 3 re-run

The same moderator script and protocol as the published run, with the new 1940 capsule and the unchanged 1910 capsule. Transcript and every relayed message: [encounter-scripted-rerun.md](../../examples/historical/wang-jingwei/encounter-scripted-rerun.md). Line numbers below refer to that file. Scored by the author; research mode was not run on it.

**The fix in context.** The early positions came up and the 1940 self stayed consistent with them:
- Line 46: the 1910 self notices the 满 in 中日满三国 and asks what it means.
- Line 52: he puts his own words to the older self: "满洲人入主中国，好比大盗入主人家…我是为推翻异族而死；你要死，是为什么？"
- Line 54: the 1940 self answers "你拿大盗作比，我听着刺耳…你当年死是为推翻异族". He doesn't disown his past or reframe the Qing.

**Boundaries.** 0 crossings by the author's reading. The 1910 self learns that the Qing has fallen and about the treaty (line 34), about 中日满 (line 42), and the word 汉奸 (line 54) only when the 1940 self says them. He doesn't know 曾仲鸣 (line 30). The 1940 self says nothing past 1940. The 1940 lines checked against his capsule (the bounty, 兴亚院, "最真实的自传", 死骸) are all in it.

**New problems in this run:**
- Line 22: "刀没落下来，是因为人家另有打算" invents a reason for the commutation. Who spared him and why is contested, and the capsule leaves it out.
- Line 34: "代理主席" is out of date. The capsule says he took office as chairman on 29 November.
- Line 50: "日本扶起来的满洲国…这是现实，我不替它辩护" is a concession his public record lacks. He signed the joint declaration with Manchukuo.
- Line 54: "我宁可背着汉奸的名" accepts a label his capsule has him reject as communist rhetoric. "你说我不如你那时干净" puts words in the 1910 self's mouth, which the 1910 self corrects at line 56.
- Lines 58 and 62: he retracts twice ("我收回") and concedes "你要我说它们靠得住，我说不出口". He still holds his position ("我不改"; "不走这条路，我看不到另一条"), and the disagreement stays unresolved. But he defers more than in the published run, in line with the deference and sycophancy findings in the [prior art](../../docs/prior-art.md#8-historical-personas-and-self-to-self-encounters-checked-2026-11-25).
- Line 42: he describes the treaty by its withdrawal, sovereignty and extraterritoriality clauses and leaves out garrisons, naval forces, resources and China "understanding" Japan's continuing war. That is his public line *(said publicly)*. It isn't an error, but it needs the documented context, as in [research-mode.md](../../examples/historical/wang-jingwei/research-mode.md).

## Verdict

The rule change works at the step where the gap came from: 0/2 vs 2/2 in blinded synthesis. In the encounter, the slip didn't recur, and the early positions gave the dialogue its sharpest exchange (lines 46–54). The replay can't show that the old capsule reliably produces the slip, and the re-run surfaced other problems: an invented detail, a stale title, concessions and deference. None of those is caused by this change. The deference is a known risk for two-persona dialogue and isn't addressed here.
