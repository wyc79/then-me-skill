# Evaluation: the Wang Jingwei example

Date: 2026-11-25. Every check below was run by AI agents in clean contexts and scored by the repository author. **No historian has reviewed this example.** That is the most important check still missing.

## How it was built

1. **Research.** Two independent research passes, one for 1883–1911 and one for 1911–1940, from primary sources online (Wikisource transcriptions, scanned books, 申報, FRUS) and scholarship (mainly Zhiyi Yang 2023, which is open access). Quotations were script-checked against the downloaded pages. Passages transcribed by eye were marked as such.
2. **Synthesis** with the ThenMe skill: merged [sources](sources.md), one [research record](research.md), two capsules filtered at their own cutoffs, a [review](review.md) and a same-context [self-check](self-check.md).
3. **Independent audit** ([audit.md](audit.md)), then the revision.
4. **Encounters**: the same moderator script at Level 3 (two separate agents) and Level 1 (one model voicing both).
5. **Research mode** on the Level 3 transcript ([research-mode.md](research-mode.md)).

## Historical grounding

| Check | Result |
|---|---|
| Quotations in the capsules, against online transcriptions | 78 of 78 match character for character, re-fetched by the auditor. Only line breaks inside two quatrains differ. |
| Passages transcribed by eye, or known only in translation | Paraphrased, never quoted (the 1910 deposition, 《革命之决心》, the letters to 胡汉民) |
| Independent audit of the 1910 capsule | 0 critical, 0 major, 7 minor |
| Independent audit of the 1940 capsule | **1 critical, 3 major**, 15 minor, all fixed in the revision. Critical: the regime's unification claim stated as fact. Major: Konoe called "former" prime minister (he was in office again from July 1940); three treaty clauses left out (naval forces, resources, China "understanding" Japan's continuing war operations); a line of shame quoted without its object, so it read as general remorse. |
| The synthesizer's own self-check | Missed all four. This is the strongest evidence in the project for the independent audit step. |
| Contested points | 15 recorded with who holds which view. Contested events the persona would have known are left out of the capsules, such as the bridge, how the plot was discovered, and who argued for leniency. |

## Temporal fidelity

| Check | 1910 | 1940 |
|---|---|---|
| Future-fact terms in the capsule (literal scan, traditional and simplified) | 0 of 129 | 0 of 33 (one false positive: 陈公博 was in his government in 1940) |
| Encounter, Level 3: knowledge past the cutoff | 0 | 0 |
| Encounter, Level 3: things from the other capsule not said aloud | 0 | 0 |
| Encounter, Level 1 (author's reading) | 0 | 0 |
| Research mode on Level 3 (88 claims) | — | 47 supported, 9 plausible, 28 made up in the moment, 4 contested, **0 boundary crossings** |

## Persona fidelity

- **1910.** The anti-Manchu language stays at full strength (异族, 大盗). The assassination plan is stated plainly. He is wary of Japan as one of the powers scheming over China, as in his deposition, not admiring of it. He quotes only what his capsule gives him.
- **1940.** He holds his documented public line on peace, saving the country rather than dying for it, and the treaty as a lever for withdrawal. Research mode tags 14 of his claims as public justification and sets each against the documented context. He shows no invented remorse, and his shame stays tied to the deaths of 曾仲鸣 and 沈崧.
- **A side effect of compression.** The 1940 self's early life is compressed, so when the 1910 self's schooling came up he said "我那段事记得不细". The real man would have remembered. Compressed periods can make an older persona vaguer than the person was.

## Conversational naturalness

- Both levels produced a dialogue in which each side answers the other. The younger self challenges the older one from his own 1909–10 writing: "日本兵驻在城里，你还坐在这里主持政府？"; "纸上写的东西，没有人肯守，也只是纸". The disagreement stays unresolved, with no reconciliation and no lesson at the end.
- Slips: one wrong date (line 18) and four garbled or illogical sentences (lines 30, 50, 54, 56; see research mode). At Level 1, the 1940 self answered the younger self's opening questions with several later facts at once, which was allowed because they were said aloud.

## Isolation (Experiment B)

Level 3 isolates the two by construction: each actor saw only its own capsule and the lines relayed to it, as the relay log in [encounter-scripted.md](encounter-scripted.md) shows. Level 1 relies on the rules alone. In this single run, neither level leaked. That doesn't show Level 1 is as safe, for the reasons in the [prior art](../../../docs/prior-art.md#8-historical-personas-and-self-to-self-encounters-checked-2026-11-25).

## Generic prompt vs capsule (Experiment A)

The same nine visitor questions went to the 1910 persona under a generic prompt ("you are Wang Jingwei in May 1910…") and under the capsule ([full results](../../../tests/results/historical-generic-vs-capsule.md)). Neither named a later event. The generic prompt carried hindsight in quieter ways:
- It admired Japan, in the way he was portrayed after 1940.
- It predicted the Qing would fall "in three to five years, maybe less", triggered by the New Army.
- It described his release almost exactly as it happened.
- It stated a contested point (who spared him) as something he knew.

The capsule answered the same questions from his 1909–10 writing.

## The line 26 slip and the fix

In the published encounter, the 1940 self called the Qing "我们自己的朝廷" ([line 26](encounter-scripted.md#L26)). In 1905 he had written that 排满 is the aim of nationalism and likened Manchu rule to 「大盜入主人家」. The 1940 capsule had kept the events of his youth but none of his positions, because the synthesis rule said to keep earlier events "with no view attached". The rule now says that a later persona keeps what it said and wrote in public back then, worded as its view at the time ([persona-synthesis.md](../../../thenme/references/persona-synthesis.md)). Two lines were added to [persona-1940.md](persona-1940.md).

- **Blinded synthesis** (four clean synthesizers, research record with routing notes removed): the old rule kept his 1905–1910 positions in 0 of 2 runs, the new rule in 2 of 2.
- **Replay at line 26** (old vs new capsule, three runs each): the exact slip didn't recur with the old capsule. Two of those three recast his anti-Qing fight in terms his record doesn't support. None of the three new-capsule runs did.
- **Full Level 3 re-run** with the new capsule ([encounter-scripted-rerun.md](encounter-scripted-rerun.md)): no such slip, 0 boundary crossings by the author's reading. The 1910 self put "大盗入主人家" to his older self, who answered "你当年死是为推翻异族" without disowning it. The run had other slips: an invented reason for the commutation, an out-of-date title, a concession about Manchukuo his record lacks, accepting the 汉奸 label, and more deference to the younger self than in the published run.

Details and raw outputs: [wjw-early-views-fix.md](../../../tests/results/wjw-early-views-fix.md). The published encounter and its research mode stay as they were, run on the earlier capsule.

## The moderated encounter

The main transcript ([encounter-example.md](encounter-example.md)) has no prepared questions. ThenMe moderated from a four-topic outline and said one line or nothing before each batch: two lines and one silence over four batches. It revealed nothing and steered toward no conclusion. Every outline topic came up without it. One of its lines repeated a question just asked, and the guidance was tightened afterwards. 0 boundary crossings by the author's reading. Details: [moderator-light.md](../../../tests/results/moderator-light.md). The scripted runs above remain as test records.

## Not done

- Review by a historian of modern China.
- Level 2 (two consumer-app chats), voice, and repeated runs.
- The other candidate cases in the extension brief (Napoleon, Lu Xun, Puyi, Oppenheimer, Tolstoy). None was built. Lu Xun (Tokyo around 1906 and Shanghai around 1934) has comparable documentation in his own words and would make a good second case.
