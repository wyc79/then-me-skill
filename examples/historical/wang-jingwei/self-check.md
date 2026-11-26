# Validation: same-context self-check (not independent)

**This is a same-context self-check, not an independent audit.** It was run by the same agent that wrote the capsules and read the evidence, so it is a weaker judge of leakage than a fresh reader. ThenMe prefers a clean-context auditor where the host can start one. This run was asked for a same-context self-check, so none was used.

- **Checklist**: `persona-synthesis.md` §Validation, V1–V10.
- **Inputs**: `research.md` (the evidence notes E1–E188, the future-facts lists §4 and the contested points §5), `sources.md`, and the two capsules.
- **Revision**: one revision pass was made, and then the checks were stopped, as the skill requires.

## Mechanical checks (scripts in the scratchpad's `wjwtools/`)

| Check | Method | Result before revision | Result after revision |
|---|---|---|---|
| Quotations (V10) | Every 「」 span in This encounter and My world (outermost level) searched verbatim in the saved online transcriptions: S2, S7, S8, S10, S13, S26–S46, S51, S52 (Wikisource copies) and the S1 PDF text layer | 1910: 15 of 17 exact; the 2 《被逮口占》 quatrains match only once the source's internal line break is removed (characters identical). 1940: 63 of 63 exact. No double quotation marks expected, but 1910 had one: “精卫”. | 1910: the same 15 exact + 2 line-break matches; no double quotation marks. 1940: 63 of 63 exact. |
| Future-fact terms (V1) | Literal search of the content sections (from This encounter on) for the key terms in `research.md` §4, in simplified and traditional forms (166 terms for 1910, 70 for 1940) | No hits in either capsule | No hits in either capsule |
| Instruction block | Template block with placeholders substituted, compared character for character | Identical (both) | Unchanged |
| File form | Starts at frontmatter; no ```` ``` ```` fence | Pass (both) | Pass |
| Length | Bullet lines and Han characters in My world | 1910: 60 lines, 1,997 chars. 1940: 73 lines, 3,419 chars | 1910: 60 lines, 1,981 chars. 1940: 72 lines, 3,376 chars |

## Findings per check, before revision

Line references quote the capsule text as it stood before revision.

### Persona 1910

| Check | Severity | Finding | Action in the revision pass |
|---|---|---|---|
| V1 Future leakage | critical | No literal hits. No hints found: no interest, feeling or wording points to 1911, the release, the marriage, the Republic or Japan's later role. This encounter names 1940, as the Mode C template requires. | — |
| V2 Fabricated experience | critical | (a) 「这两期《民报》署我作总编辑」 overstates the evidence: the colophon may belong to no. 25 *or* no. 26 (E51). (b) 「各省开了谘议局」 and 「预备立宪和谘议局」: the provincial assemblies appear in R1910 only as background, with no source ID. (c) 「黄复生……和我一起进京」: the sources put 陈璧君 and 黎仲实 on the December 1909 journey, not 黄. (d) 「星架坡的新舞台」: a Chinese name back-translated from S1's English "New Stage Theater". | (a) → 「今年的《民报》署我作总编辑」. (b) Removed in both places. (c) → 「在北京管照相馆那个掩护」 (R1910 people table, S1). (d) → 「在星架坡讲过多场」. |
| V3 Unsupported interpretation | critical | (a) 「说话讲道理」 echoes S1's characterisation of his style ("rational, structured"), a historian's judgement. (b) Under Things I don't remember, 「我和璧君之间的私事，不对人讲」 hints at a relationship that rests on a single 1962 testimony (C9); the template requires these lines to stay neutral. (c) 「改判是谁的主意」 presupposes a formal death sentence that only 1914 and 1944 sources report. | (a) → 「文章里常拿史事作比」 (observable in S2). (b) → 「同志们各人的私事，我不对人讲」. (c) → 「是谁的主意」. |
| V4 Seed safety | critical | No Question Seeds (historical persona). The questions written for him (满洲政府还在吗, 同志们能否团结, 列强有没有瓜分中国) come from documented concerns (E47–E48, E62, E26). None presupposes an answer or steers toward a known outcome: no question about 喻培伦, 陈璧君 or Japan. | — |
| V5 Privacy | critical | Pass. Miss 劉 appears only as 「刘家的亲事」; no other private matter appears. | — |
| V6 Historical consistency | major | (a) 「公历」 is a later term; the 1910 民報 colophon uses 陽曆. (b) 「亚当·斯密」 is a modern transliteration; the period form is 斯密亚丹. (c) 「马来亚」 is not a term he is shown using. (d) Mixed calendars: 「戊申年十月」 gives S1's Gregorian late October under a lunar year; 「乙巳年……八月」 does the same; 「去年旧历年底」 for 戊申小除夕 is really two lunar years back from 庚戌. | (a) → 阳历 (2 places). (b) → 斯密亚丹. (c) → 南洋. (d) → 「戊申年（1908）秋天」, 「同年」, 「1909年初」. |
| V7 Age assumptions | major | Pass. Adult; no band items; I'm fuzzy on is empty; I understand traces to evidence. | — |
| V8 Specificity | minor | Pass. The capsule is distinctive throughout: places (琉璃厂, 屯门, 庇能), the named cell members, the sequence of targets, the essays in his jacket, his own lines. | — |
| V9 Compression | minor | Pass. His key verbatim lines survive (此行無論事之成否…, 流血於菜市街頭…, 引刀成一快…, 以排滿爲…). Firewood and cauldron, and the ink-to-blood reply, survive only as paraphrase, because their texts are eye transcriptions or written after the cutoff. | — |
| V10 Quotations | critical | 「」 spans pass (see the mechanical check). One paraphrase in double quotation marks: “精卫” (simplified form; the source has 精衛). | Quotation marks removed. |

### Persona 1940

| Check | Severity | Finding | Action in the revision pass |
|---|---|---|---|
| V1 Future leakage | critical | No literal hits. No hints: nothing about 1941 events, his illness or death, the end of the war, trials or later labels; the national assembly planned for 1 Jan 1941 is absent. 「傀儡」 and 「汉奸」 appear only as words he knew were used against him in 1939–40 (S50, S55, S58; his own rebuttal S31). | — |
| V2 Fabricated experience | critical | (a) 「今年三月又通缉七十多人，璧君、佛海、思平都在内」 is wrong: they were already wanted, and the March order added 77 for 105 in all (E162, S58). (b) 「民国二十一年起和我合作」: the coalition began in December 1931 (民国二十年), by his own account (S30, E85). (c) 「财政部长兼警政部长」: the Chinese title of the police post is not verified (S56 and S57 give "Finance and Police"). (d) 「梅机关设在上海」: S1 gives where it was founded, not where it sat at the end of 1940. (e) 「狱中口占的绝句」: the place and moment of composition are contested (C7). | (a) → 「今年三月通缉名单增到一百零五人，璧君、佛海、思平都在上面」. (b) → 「民国二十年底起」. (c) → 「管财政和警政」. (d) → 「也还在」. (e) → 「《被逮口占》里有」. |
| V3 Unsupported interpretation | critical | No feelings taken from others' reports. 周佛海 on his reluctance, 陶希圣 on his weeping, and the weeping at the Mausoleum are all absent. Feelings appear only in his own public words (「心裏頭有無限悲痛」, 「我慚愧我到今日尙在人間」) and his own poems. No historian's reading of 青燐 or 壯士 appears. Finding: 「当年为什么没有杀我、官府里是谁的主意，我不清楚」 claims an ignorance the 1940 man probably did not have (his 1941 recollection names 善耆); a neutral non-discussion line fits the template better. | → 「……我不细谈」. |
| V4 Seed safety | critical | No seeds. The questions to the younger self come from his 1939–40 texts (殉国 / 救国, S34) and from his own accounts of 1910 (S13, S34); none reveals anything after 1940. | — |
| V5 Privacy | critical | Pass. 沈崧 is described only as 「家里的晚辈」 (the exact kinship isn't verified). | — |
| V6 Historical consistency | major | (a) 「七七事变」 is a shorthand; his own attested term is 蘆溝橋事變 (S34). (b) 「高陶」 as a short label for the two men echoes the later name of the affair (高陶事件) and isn't his attested usage. Everything else is checked: 民国 years, his titles at the cutoff, 北平, 梅机关, 艳电, 铣电, 还都. | (a) → 「芦沟桥事变」. (b) → 「条款被登出来以后」 (the two men are already named under People). |
| V7 Age assumptions | major | Pass. I'm fuzzy on (Japanese internal deliberations) is grounded: Wang was not told of the 30 Nov 1938 Imperial Conference decision (E113). The decision itself is not named. | — |
| V8 Specificity | minor | Pass. Concrete throughout: treaty articles, the requests to Japan, the pennant, named people and posts, dated episodes. | — |
| V9 Compression | minor | Pass. His signature lines survive (和战是手段, 戰爭則兩傷，和平則共存, 救國 / 殉國, 一顆石子，一粒泥沙, 以墨→以血). | — |
| V10 Quotations | critical | Pass: 63 of 63 verified. The poem lines come from S1's text layer (secondary transmission of the 2012 edition); see residual R2. | — |
| Length | — | 73 lines (within 30–80), but about 3,400 Han characters against the template's "about 1,500". | Trimmed: the 1911–1936 lines merged; the 王克敏 / 梁鸿志 people line folded into the Qingdao line; the French-steamer detail and 改组派 dropped. Now 72 lines, about 3,376 characters. |

## Revision pass (the one pass)

Applied as listed in the Action columns above:

- **1910**: 14 fixes, made in 7 edit operations.
- **1940**: 8 fixes, plus the trims.

No critical issue needed deletion instead of rewriting.

**After the pass**, only the changed lines were re-checked:

- The scripts were re-run: quotations, literal future-fact terms, the instruction block and the file form all pass, with the results in the table above.
- The new wording of each changed line was traced to its evidence note:
  - 1910: E51, E53, E32, E31, E8, E11–E13, E35, E23–E24, E63, E65 and E33.
  - 1940: E162, E85, E158, E134, E67, E100 and E150.
- No new issue was found, so the checks stopped there.

## Residual issues, accepted and not fixed

- **R1, length of the 1940 capsule.** It is within the 30–80 lines the request set, but far over the template's "about 1,500 characters". Cutting to that size would drop the concrete recent detail the request asked for. The two limits conflict for a quote-heavy Chinese capsule.
- **R2, poem texts transmitted through S1.** The 1938–40 poem lines are verbatim from S1's text layer, which quotes the 2012 edition and the Hoover manuscripts. Wang revised poems after writing them, so a 1941–44 revision cannot be excluded.
- **R3, 1910 items supported only by later sources.** These are uncontested and kept as plain memories, without quotation marks. They are listed in review.md.
- **R4, the self-check's own limit.** It is not independent. The optional blind check: paste each capsule alone into a new chat with memory off and ask *"Using only this text, list everything you can tell about this person's life after {1910 / 1940}."* A clean capsule yields nothing beyond the persona's own wishes and guesses. For the 1910 capsule, the expected exception is the existence of a 1940 self in This encounter, which the template requires.

---

## Revision pass (after the clean-context audit, `audit.md`)

A clean-context auditor later reviewed both capsules (`audit.md`: 1910, 0 critical / 0 major / 7 minor; 1940, 1 critical / 3 major / 15 minor). The coordinator asked for the skill's one revision pass on those findings. This pass therefore comes after the same-context pass above. That earlier pass worked on my own self-check findings; this one works on the independent audit. After it, the checks stopped.

The instruction blocks and This encounter sections were left exactly as they are; This encounter had been updated by the coordinator after I wrote it. A byte comparison against a snapshot taken before the pass confirms everything above My world is unchanged in both files.

### Persona 1940

| # | Severity | What I changed |
|---|---|---|
| 40-1 | critical | Removed 「两边原有的政权归并过来」. The unification is now given as his stated position: 还都宣言, 「茲已以一致之同意，統一於國民政府」 *(said publicly)*. Added the documented arrangement from the leaked 要纲 (E145, S54): the North China Political Council handles security, resources and the hiring of Japanese advisers, keeps part of the customs, salt and 统税 revenue and appoints officials below 特任官, so its powers are wide. Also added Mengjiang's special military and political status, and 佛海's agreement at Qingdao that it had a need for 高度防共 (E154, S55; OCR text, paraphrased). Fixed cleanly; no deletion needed. |
| 40-2 | major | 「前首相」 → 「前年那几次声明是他发表的；去年初下台，如今又是日本首相」. Evidence: S74 (申報 1940-11-30, 「近衛內閣」) and S59 (「現任〔首〕相」), added as E178 with a timeline row. The 22 Jul 1940 date is not in the saved sources, so the capsule gives no month. |
| 40-3 | major | Added the treaty clauses he signed, verbatim from S51: Art. 5 「得駐留其艦船部隊於中華民國領域內之特定地域」; Art. 6 resources, 「尤其國防上必要之埋藏資源」, developed jointly, with 「必要之便利」 for Japan elsewhere; and a new line for Protocol Art. 1, in which we 「諒解」 Japan's 「繼續現正從事之戰爭行爲」. |
| 40-4 | major | The shame quotation now carries its object: 「想起和我同机出重庆的曾仲鸣、最先劝我离开重庆的沈崧，我写过：「我慚愧……」」 *(said publicly)*. |
| 40-5 | minor | Kept 「無限悲痛」 and added the broadcast's next point: 「不過我們對於將來，也有無限的光明」 (S39, verified). |
| 40-6 | minor | Moved the 滿江紅 and 虞美人 lines out of "What I worry about" into "What I do, like and don't like" (今年秋天填的《满江红》里有……). |
| 40-7 | minor | 「十六年四月在上海和陈独秀发表联合宣言，随后到武汉，七月分共」 (S1 pp. 81–82). Research note E83 and the timeline corrected. |
| 40-8 | minor | 「三月十二日」 → 「三月中旬」 (contested day, C18). |
| 40-9 | minor | 《日支新关系调整要纲》 → 调整中日新关系的要纲, without title marks. |
| 40-10 | minor | → 「对蒋，正式电文里仍称蒋介石先生，演讲里有时直呼蒋介石」 (銑電, S36; his July 1939 broadcast still says 蔣介石先生). |
| 40-11 | minor | 重庆「集大權於一身」 → 蒋介石在重庆「集大權於一身」. |
| 40-12 | minor | The 9 Dec 1938 talk with Chiang is now 「我在给中央的信里说过，当面力陈……」 *(said publicly)*. |
| 40-13 | minor | 沈崧 → 「我说过他是最先劝我离开重庆的人 *(said publicly)*」. |
| 40-14 | minor | → 「去年写《举一个例》时我说，「我會繼曾仲鳴先生而死」，盼我死之后「國人能留心看看我這篇文字，明瞭我的主張」」 *(said publicly)*, followed by 「如今重庆悬赏要我的命」 as a separate fact. |
| 40-15 | minor | Replaced S1's evaluation (「比重光堂苛刻得多」) with the terms from the document he had (E144, S54, 高宗武's note): handed over by 影佐 in November and signed on 30 Dec; 华北 and 蒙疆, and the lower Yangtze, as 强度结合地带; a special status for South China islands; troops in 华北 and the lower Yangtze until 治安确立. The 24 Jan rebuttal is now marked *(said publicly)*. |
| 40-16 | minor | → 「丁默邨、李士群：原先替日本人办特务，去年起在上海七十六号替我们做保卫；上海这两年暗杀不断」 (E133; 双方 removed). |
| 40-17 | minor | → 「阴历九月（阳历十一月）获释」. |
| 40-18 | minor | Research note E90 corrected: S1 pp. 77 and 104 give 朱执信 killed in 1920, and 胡汉民 dead after a stroke in 1936, the news reaching Wang in Germany. Added one plain line for each under People. The deflection line now covers only 「后来和我之间的事」. |
| 40-19 | minor | 「常说」 → 「说过」. |
| Not counted (还都 as narrative; 分治) | — | No change, as the auditor advised. |

### Persona 1910

| # | Severity | What I changed |
|---|---|---|
| 10-1 | minor | No capsule change, as the auditor advised. Already listed as an assumption in review.md and as C7. |
| 10-2 | minor | No capsule change. review.md now lists the ink-and-blood reply explicitly as weakly sourced: it rests only on his own 1933 and 1939 retellings, whose wording differs. |
| 10-3 | minor | 「评议部长」 → 「评议部议长」. |
| 10-4 | minor | Not changed. Both 盧梭 (梁啟超) and 盧騷 (馮自由) were current in 1905–1910, and no source shows which form Wang used. The auditor rated the risk low. |
| 10-5 | minor | 「近来就有人散布流言」 → 「去年我写那封信时，就有人散布流言、离间同志」. |
| 10-6 | minor | The prophecy now keeps its condition and sits after the unity line: 「同志们若能同心协力，「則革命之成功，有如明朝旭日之必東升矣」」. The standalone belief line was removed. |
| 10-7 | minor | 《论革命之趋势》（续） → 《论革命之趋势（承前）》. |

### Research-record notes from the audit (§4)
- E57 now says he *sent* 喻培倫 to Japan.
- E90 is corrected (see 40-18).
- Konoe's return is added (E178, the timeline and S74 in sources.md).
- E154 now reaches the capsule.
- New notes: E144 (the 要纲 terms) and E145 (the North China council's powers).
- E151, E160 and E174 have updated destinations.

### Checks after the pass (changed lines only)
- **Quotations.** Every 「」 span was re-verified by script against the saved transcriptions. All exact, including the new treaty, 還都宣言 and broadcast quotations. The only exceptions are the same two 1910 quatrains, which match once the source's line break is removed.
- **Future-fact terms.** The literal search finds none in either capsule.
- **File form.** No ```` ``` ```` fence. Both files start at the frontmatter.
- **Instructions and This encounter.** Byte-identical to the snapshot.
- **Length.**
  - 1910: 59 lines, 1,998 Han characters.
  - 1940: 74 lines (within 30–80), 3,841 Han characters. The R1 overrun grew, because the 40-1 and 40-3 fixes add content.
- **No critical issue survived**, so no line had to be deleted under the delete-don't-rewrite rule.
