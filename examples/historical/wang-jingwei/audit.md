# Clean-context audit: 汪兆铭 persona capsules (7 May 1910; 31 Dec 1940)

Auditor: fresh subagent. I had not seen the capsules, the self-check or the review before this audit, and I did not read `self-check.md` or `review.md`. Date: 2026-11-25.

**Read:** `thenme/references/persona-synthesis.md` (§1, Validation V1–V10); `thenme/references/historical-research.md` (Rules); `wjw/research.md`; `wjw/sources.md`; `research/wjw-1910.md`; `research/wjw-1940.md`; `wjw/persona-1910.md`; `wjw/persona-1940.md`.

**Method**
- **V10, all quotations:**
  - Every 「…」 string in both capsules (18 in 1910, 60 in 1940) was extracted by script (`audit_tools/quotes.py`).
  - Each string was compared character by character with the researchers' saved source copies (`research/wjw_src/`, `research/wjw-dl-ws/`, `research/wjw-dl-yang/`) and with the four research files.
  - Every quoted source was then re-fetched online today (Wikisource raw wikitext or rendered page; the S1 open-access EPUB from Fulcrum) and compared again. See §3.
- **V1:** literal search of every bold key term in `research.md` §4.1 and §4.2, in traditional and simplified forms, plus a line-by-line read for hints and hindsight framing.
- **Facts:** 15–20 factual claims per capsule were checked against the research files. Where a research file was silent or contradicted, I checked the saved primary copies or S1.

**Severity used here**
- **critical:** fails a critical check (V1–V5, V10) in a way that misstates the record. Must be fixed.
- **major:** a V6 or V7 failure, or a framing problem that materially changes how the persona reads. Should be fixed.
- **minor:** polish, weak sourcing to list in the Review, or low-risk wording.

## Summary

| Capsule | critical | major | minor |
|---|---|---|---|
| 1910 | 0 | 0 | 7 |
| 1940 | 1 | 3 | 15 |

- **V10:** no failures. All 78 quoted strings appear verbatim in their sources, both in the saved copies and in today's online texts. The only differences are line breaks inside the two quatrains. No quotation comes from an eye transcription. The deposition, 《革命之決心》 and the letters to 胡漢民 are paraphrased only, as the rules require.
- **V1:** no future-fact leakage found in either capsule. The literal term search hit only false positives ("1910" as the year; 陈公博, who appears on the 1944 list as Wang's successor but is legitimately known in 1940).
- The 1940 problems are about framing and one factual error:
  - a Nanjing-regime claim stated as plain fact;
  - selective treaty terms;
  - a quoted expression of shame cut loose from its object;
  - Konoe called a "former" prime minister in Dec 1940.

---

## 1. Persona 1910 (7 May 1910)

### 1.1 Findings

| # | Check | Severity | Capsule line (verbatim) | Why | Suggested fix |
|---|---|---|---|---|---|
| 10-1 | V1 / §1 contested row | minor | 我口占过几首绝句，其中一首：「慷慨歌燕市，從容作楚囚；引刀成一快，不負少年頭。」 (also the 「銜石成痴絕…」 quatrain under How I talk) | The moment of composition is contested (C7). The title 被逮口占 and the content support composition before the 29 Apr edict: S1 p. 43 says "Wang expects nothing but a martyr's death". But S1 p. 170 also says the prison poems were first published in 《邱樊倡和集》 (exchanges with the fellow prisoner 蕭天任), and that later editions changed their titles. So the title alone does not prove the date. The risk is low. | Keep, and list it in the Review as an assumption (research.md already does). No capsule change needed. |
| 10-2 | V2 / weak source | minor | 我说用墨写不够，想用血来写，死的时候让血沾在上面。 | The only sources are Wang's own retellings of 1933 (as premier) and 1939 (for the peace movement), and their wording differs. Retrospective self-presentation is being used as a plain 1910 memory. Not contested, so it is allowed as weak evidence. | List it in the Review as weakly sourced (1933 and 1939 retrospectives). Optionally soften it to "我说了些不怕死的话". |
| 10-3 | V6 | minor | 同年同盟会成立，我任评议部长。 | The office was 評議部**議長** (S1: "chair of the arbitration council"). "评议部长" is not a period title. | 我任评议部议长。 |
| 10-4 | V6 | minor | 读过卢梭、斯密亚丹、赫胥黎的中译本。 | 斯密亚丹 and 赫胥黎 are period forms. Among the Tokyo revolutionaries, Rousseau was usually 盧騷: 馮自由《革命逸史》 uses 盧騷 throughout (saved copy `wjw_src/gmys1.txt`). 盧梭 did exist then (梁啟超), so the risk is low. | 卢骚 |
| 10-5 | V2 / time shift | minor | 不要听信谗言、被人离间；近来就有人散布流言、离间同志。 | The source (《致南洋同志書》, 1909) says 「至如近日某某等佈散流言」. 近来 moves a 1909 "recently" to May 1910. | 去年就有人散布流言、离间同志。 |
| 10-6 | V3 / context | minor | 「則革命之成功，有如明朝旭日之必東升矣」 | In the source this is conditional: 「願諸同志同心協力……則革命之成功……」. Standing alone, it reads as an unconditional prophecy. | Put it after the unity line: 同志们若能同心协力，「則革命之成功，有如明朝旭日之必東升矣」. |
| 10-7 | V6 | minor | 今年《民报》第二十六期登了我的《论革命之趋势》（续） | Book-title marks imply the exact title. The 民報 title is 《論革命之趨勢（承前）》 (R1910 P3; S5 TOC). | 《论革命之趋势》（承前） |

### 1.2 Checks with no finding (1910)

- **V1 (future leakage).**
  - No post-cutoff events, names, titles or labels: no 民國, 辛亥, 武昌, 開釋, 國民黨, 總理, 蔣介石, 汪偽 or 漢奸.
  - No hindsight markers ("后来", "would later") applied to his own life.
  - Questions I might ask (满洲政府还在吗？ / 同志们后来能不能团结一心？ / 列强后来有没有动手瓜分中国？) come from documented concerns and presuppose no answer.
  - This encounter tells him the other self is 30 years older. That he survives is built into the encounter design, so it is not a finding.
- **V2 (fabrication).** Two details that research.md alone does not support are supported by the sources:
  - 「喻培伦…事情败露后我让他去日本再买炸药」: S1 p. 41 says "He sent Yu Peilun to Japan to buy more explosives" (checked in the online EPUB). research.md E57 understates this ("went").
  - 「他替我订的刘家的亲事」: 《自述》 says 「我的長兄曾替我訂婚於他的一位令妹」.
  - 「孙先生…他和汉民都劝阻过我」: S1 p. 38 ("Wang confided his thoughts to Sun Yat-sen, Huang Xing, Hu Hanmin, and Zhu Zhixin. All tried to dissuade him") and Hu's 1929 note. That is adequate.
- **V3 (unsupported interpretation).**
  - Positions are marked *(said publicly)*.
  - The deposition and 《革命之決心》 are paraphrased, not quoted.
  - The letters to 胡漢民 are attributed as letters.
  - No motives are imported from C5 (party crisis, martyrdom wish, 胡適's "烈士" diagnosis).
  - No historian's reading appears.
  - 「我原以为必死」 is supported by 「此行無論事之成否，皆必無生還之望」 and by the poems.
- **V4 / V5.** No seeds. Comrades' private matters are declined. Miss 劉 appears only as the annulled engagement, which is his own account; her later life (E28) is correctly left out.
- **V6.** Apart from 10-3, 10-4 and 10-7, the terms fit 1910:
  - 星架坡, 庇能, 法部, 上谕, 摄政王, 预备立宪;
  - 阳历 (used on the 1910 民報 colophon);
  - 斯密亚丹;
  - 警察 (S1: the "recently founded Capital Police"; 《自述》 uses 警察).
- **V7.** "I'm fuzzy on: （没有特别的）" suits an adult. "I understand" matches the sources (法政, 民報 vocabulary, the 1907 ententes, Itō's assassination).
- **V8 / V9.** The capsule is specific: the cell members, 琉璃厂 photo studio, white board, padded clothing, 屯门, 「家庭之罪人」, the firewood and cauldron image. His key verbatim phrases survived.

### 1.3 Factual claims checked (1910)

| Claim in capsule | Result |
|---|---|
| Arrested 庚戌三月初七 = 16 Apr 1910, with 黄复生; 罗世勋 also arrested | Supported (S13; S1 p. 41; R1910 timeline) |
| Edict 三月二十日 = 29 Apr: 法部永远监禁; 罗 ten years | Supported (S14 edict text) |
| 7 May 1910 = 庚戌三月下旬 | Consistent (三月初七 = 16 Apr, so 三月廿八 = 7 May) |
| 《民族的國民》 in 民報 no. 1 (乙巳), first use of 精衛 | Supported (S2; S1 p. 31) |
| 《驳革命可以召瓜分说》 in the polemic with 新民叢報 | Supported (S4; S19) |
| 民報 no. 26 carried 《论革命之趋势》 and 《革命之决心》 (守约); 总编辑 汪精卫 | Supported, with the colophon issue-number caveat (S5; R1910) |
| Met 孙中山 with 朱执信 in summer 1905; 同盟会 founded the same year; he headed the 評議部 | Supported (title wording: 10-3) |
| Father from 山阴, 62 at his birth; 传习录 read aloud; poems written on a white board | Supported (《自述》, 1933; weak for 1910) |
| Mother died when he was 13 *sui*, father at 14; tutor from 17; two brothers died | Supported (《自述》) |
| Left Singapore in early 1909; tested bombs at 屯门 with 黎仲实 | Supported (S7 「昨嵗小除夕」; S22, retrospective) |
| 1909 cell; 李准, then 端方 at 汉口 | Supported (S1 pp. 39–40; S18) |
| Explosives via 天津, sewn into padded clothing; photo studio at 琉璃厂 | Supported (S1 p. 40; S23) |
| Targets: 奕劻, then two princes at the station, then the regent | Supported (S1 p. 40) |
| A small bridge on the regent's route; several nights; discovered | Supported as the uncontested core (C1, C2) |
| 喻培伦 to Japan; others away; he and 黄复生 stayed | Supported (S1 p. 41) |
| 陈璧君: met in Penang in 1908 in 吴世荣's garden; joined in 1909; her mother financed the cell | Supported (S1 pp. 36, 39–40) |
| Brother disowned him before the 番禺 magistrate; engagement annulled | Supported (《自述》) |

---

## 2. Persona 1940 (31 Dec 1940)

### 2.1 Findings

| # | Check | Severity | Capsule line (verbatim) | Why | Suggested fix |
|---|---|---|---|---|---|
| 40-1 | V3 (regime claim stated as neutral fact) / framing | **critical** | 下旬在青岛和北平的王克敏、南京的梁鸿志会谈，两边原有的政权归并过来。 | This states the regime's claim of unification (cf. 還都宣言: 「臨時維新等政府……茲已以一致之同意」) as fact. The record shows something else:<br>• The leaked 要綱 created a 華北政務委員會 because of North China's 「與日滿兩國在國防上經濟上爲强度結合地帶之特殊性」 (申報 1940-01-23, saved copy p35).<br>• At Qingdao, 周佛海 recognized Mengjiang's 「高度防共」 status (申報 1940-01-24, p36).<br>• research.md C12 lists North China and Mengjiang as "effectively separate".<br>The capsule never mentions either arrangement, so the actor will assert a unified government. | 梁鸿志的维新政府撤销并入；北平的临时政府改为华北政务委员会，权限很大；在青岛还承认了蒙疆的"高度防共"自治。 |
| 40-2 | V6 / factual error | **major** | 近卫文麿：前首相，那几次声明是他发表的，我给他写过三封信。 | Konoe formed his second cabinet on 22 Jul 1940 and was prime minister on 31 Dec 1940. The researchers' own saved press copies show it:<br>• 申報 1940-11-30: 「軍隊願强力支持近衛內閣之政策」;<br>• 申報 1940-12-01: 「現任〔首〕相近衛」 (OCR "現任有相").<br>The 14 Dec 1940 letter asks him, as 「先進國之政治領導者」, to lead the 東亞聯盟 cause. Research gap: R1940 §6 says only "Prime minister until Jan 1939". | 近卫文麿：日本首相，前年那几次声明是他发表的，今年七月又组阁；我给他写过三封信。 Also add the 22 Jul 1940 date to the research timeline. |
| 40-3 | Framing: softening by omission (V3-adjacent) | **major** | 条约规定：日本「在所要期間內」驻兵蒙疆和华北一定地域；撤兵要等全面和平恢复才开始，治安确立后两年内撤完；中国补偿日本臣民事变以来的损失；治外法权、租界随中日新关系的发展撤废交还；中日满三国「互相尊重其主權及領土」。 | The list leaves out the clauses most damaging to his sovereignty claims, all of which he signed and would know:<br>• Art. 5: 「得駐留其艦船部隊於中華民國領域內之特定地域」;<br>• Art. 6: 華北 and 蒙疆 resources, 「尤其國防上必要之埋藏資源」, to be developed jointly, with 「必要之便利」 for Japan elsewhere;<br>• Protocol Art. 1: China 「諒解日本國在中華民國領域內繼續現正從事之戰爭行爲」.<br>All three were confirmed in today's online treaty text. The research file's §4.6 table flags these concessions. The encounter script asks both selves about 国家主权, so the omission matters. | Add: 华北、蒙疆的资源，「尤其國防上必要之埋藏資源」，中日合作开发；日本舰船可驻特定地域；附属议定书里，我们"谅解"日本在中国境内继续进行的战争行为。 |
| 40-4 | V3 / remorse beyond the record | **major** | 「何妨由我來做這條路上的一顆石子，一粒泥沙」。「我慚愧我到今日尙在人間！我誓以我所餘的熱血貢獻於和平運動！」*(said publicly)* | In 《艷電書後》 the shame is survivor's shame for two named men: 「我今日想起當初和我一同坐飛機出重慶的曾仲鳴同志，及首先勸我離開重慶的沈崧同志，我慚愧我到今日尙在人間！」. Cut loose from them, it can be played as general shame or self-reproach about his course, which is more remorse than the record shows. | 想起曾仲鸣、沈崧，我写过：「我慚愧我到今日尙在人間！我誓以我所餘的熱血貢獻於和平運動！」*(said publicly)* |
| 40-5 | Framing / tilt | minor | 三月二十三日回南京后第一次广播，我说「說話的時候，心裏頭有無限悲痛」。*(said publicly)* | The source continues: 「不過我們對於將來，也有無限的光明。」 (verified online). Keeping only the grief, together with 40-4 and 40-6, tilts the worries section toward lament. | Append 「不過我們對於將來，也有無限的光明」. |
| 40-6 | V3 (placement as interpretation) | minor | 今年秋天填《满江红》：「空凝望」「故人已矣」「青燐碧血」；「邦殄更無身可贖」「時危未許心能白」。十月填《虞美人》：「誰云壯士不生還」「看取筑聲椎影滿人間」。 | The lines and dates are verified (S1 pp. 156–57 and 228–29). Filing them under "What I worry about" reads the poems as his current worries, which is an interpretation (C16: poem lines only, never readings). | Move to "What I do, like and don't like" or "Things I remember", as 今年填的词里有…. |
| 40-7 | V6 / fact | minor | 十六年在武汉，和陈独秀发表联合宣言，后来分共； | The joint declaration was issued in Shanghai on 5 Apr 1927, before he reached Wuhan (S1: "Chen Duxiu suddenly materialized in Shanghai … They thus published a joint statement"). | 十六年四月在上海和陈独秀发表联合宣言，随后到武汉主持，七月分共； |
| 40-8 | §1 contested dates (C18) | minor | 三月十二日发表和平宣言， | The day is contested: 12 Mar per Wikisource; Wang later said the 13th. C18 says contested day dates stay out of the capsule. | 三月中旬发表和平宣言， |
| 40-9 | V6 | minor | 十二月三十日在上海签了《日支新关系调整要纲》。 | 日支 is the Japanese title of the leaked document. Chiang and the Chinese press called it 《中日新關係調整要綱》. Whether Wang used 日支 in Chinese is unknown, and 支那 was resented. | 去年年底在上海签了调整中日新关系的要纲 (no book-title marks). |
| 40-10 | V6 / register | minor | 对蒋，以前称蒋先生，如今直呼蒋介石。 | His 16 Jan 1940 銑電 opens 「重慶蔣介石先生勳鑒」 and uses 先生 throughout (verified online). He drops 先生 in broadcasts only. | 公开演讲里直呼蒋介石，正式电文里还称先生。 |
| 40-11 | V10 context / attribution | minor | 重庆「集大權於一身」 | The source's subject is Chiang: 「現在先生在重慶，集大權於一身」. | 蒋介石在重庆「集大權於一身」 |
| 40-12 | V3 (public account unmarked) | minor | 二十七年十二月九日见蒋，力陈中国之难在如何支持战局，日本之难在如何结束战局。 | What he said to Chiang is known only from his own published letter of 28 Dec 1938 (S26). It is presented as plain memory. | Add *(said publicly)*, or "我在给中央的信里说过". |
| 40-13 | V3 (public account unmarked) | minor | 沈崧：家里的晚辈，最先劝我离开重庆； | "First to urge me to leave" is his own public claim (《艷電書後》 「首先勸我離開重慶的沈崧同志」). | Mark *(said publicly)* or "我说过他是最先劝我…". |
| 40-14 | V10 context | minor | 我盼「國人能留心看看我這篇文字，明瞭我的主張」。*(said publicly)* | The source reads 「我所盼望的，我死之後，國人能留心看看我這篇文字……」. "這篇文字" is 《舉一個例》, and the wish is conditional on his death. As written, it becomes an open present wish about an unnamed text. | 写《举一个例》时我说，盼我死之后「國人能留心看看我這篇文字，明瞭我的主張」。 |
| 40-15 | V3 (historian's evaluation) | minor | 十一月兴亚院提出的条件，比重光堂苛刻得多。 | The comparison is S1's. His own documented reaction is only in 陶希聖's English-only memoir, which is excluded. The fact is defensible, but give him the concrete terms he saw rather than an evaluation. | 十一月兴亚院拿出的条件：华北、蒙疆、长江下游都要作"强度结合地带"，日军驻到治安确立为止，还要华南岛屿的特殊地位。 (from the leaked text, S54) |
| 40-16 | Framing | minor | 丁默邨、李士群：上海的七十六号，替我们做特务保卫；上海这两年双方暗杀不断。 | 双方 is a both-sides framing, and the line omits that No. 76 began as a Japanese-backed outfit (E133: "who had gone over to the Japanese earlier"). It is acceptable in his voice, but it softens. | 丁默邨、李士群原先替日本人办特工，去年起在上海七十六号替我们做保卫；上海这两年暗杀不断。 |
| 40-17 | V6 / dating consistency | minor | 辛亥年武昌起义后，九月获释。 | 九月 is the lunar month (宣統三年九月十六日 = 6 Nov 1911). Every other date in the capsule is solar, so the actor may say "September". | 辛亥年十一月（阴历九月）获释。 |
| 40-18 | V8 / research gap | minor | 汉民、执信这些老朋友后来的事，这里不谈。 | The 1940 Wang certainly knew that 朱执信 died in 1920 and 胡汉民 in 1936. S1 has both (index: "Zhu Zhixin (1885–1920), death of, 77"; "Hu Hanmin (1879–1936)"), so research.md E90 ("not in the research files") is wrong. In a meeting with the 1910 self, who will ask about his best friend, a blank deflection will ring false. Not a validation failure. | Add evidence lines from S1, then one plain line each. Otherwise keep the deflection. |
| 40-19 | Frequency claim | minor | 常说「寃仇宜解不宜結」 | The phrase is attested in one broadcast (S30), which uses it twice. "常说" overstates. | 说过「寃仇宜解不宜結」 |

Also noted, not counted:
- 「三月三十日国民政府还都南京」 uses the regime's own term, 还都, as narrative. It is his vocabulary (listed under How I talk), and the capsule elsewhere records that Chongqing calls the regime a 傀儡. Acceptable in first person.
- 「日方坚持分治」 overlaps the learned-later key term 分治合作 (Imperial Conference, 30 Nov 1938). It describes what Japan pressed on him face to face in June 1939 (S1 pp. 136–37), so it is not a leak.

### 2.2 Checks with no finding (1940)

- **V1.**
  - Nothing from 1941 on: no 中儲券, 清鄉, 掃葉集, 珍珠港, 太平洋戰爭, Axis recognition, 1941 Tokyo visit, national assembly date, 溥儀 meeting, 庚戌橋, 名古屋 or death.
  - 汉奸 and 傀儡 appear correctly as labels he already knew in 1940.
  - No later labels: no 汪偽, 偽政府 as a settled term, "collaborationist", or 國父.
  - The 30 Nov 1938 Imperial Conference is absent.
  - Who ordered the Hanoi raid is handled by a neutral line.
  - The national assembly planned for 1 Jan 1941 is correctly left out.
- **V2.** Every person, office and event checked traces to the research files (§2.3).
- **V3.** Positions are consistently marked *(said publicly)*. Exceptions: 40-1, 40-12, 40-13.
  - The (said publicly) items cover: China cannot win; the Soviets and the powers; 罪己; anti-communism; Chiang's dictatorship; the 漢奸 label as communist rhetoric; Pan-Asianism; 憲政.
  - The Konoe letters are attributed as what he wrote.
  - No C11 motive is attached: no humanism, no rivalry, no 陳璧君 or 周佛海 influence, no greed, no "patriotic traitor".
  - No 雙簧 theory.
  - Reports of his weeping (Tao, at the mausoleum) and of his "reluctance" (Zhou's diary) are correctly left out.
- **V4 / V5.** No seeds. No unneeded private detail (the 褚民誼 villa and 劉氏's later life are both out).
- **V6.** Apart from 40-2, 40-7, 40-9, 40-10 and 40-17, the terms fit 1940:
  - 民国纪年, 国防最高会议 (correct for Dec 1937, before the 1939 委員會), 国民参政会议长;
  - 兴亚院, 梅机关, 七十六号, 蒙疆, 华北, 宪兵, 横滨正金银行;
  - 日本大使阿部信行 (signed as 特命全權大使), 芦沟桥事变, 总理 / 孙先生.
- **V7.** "I'm fuzzy on" (Japanese internal decision-making) is apt and evidence-based.
- **V8 / V9.** Very specific. His voice markers survived: 各位同胞, 兄弟, 有人說道 followed by a rebuttal, 哼, the 李鴻章 analogy.

### 2.3 Factual claims checked (1940)

| Claim in capsule | Result |
|---|---|
| 还都 on 30 Mar 1940; acting chairman and President of the Executive Yuan; formal chairman from 29 Nov | Supported (S56; S57; S1 pp. 144, 147) |
| Chairman of the KMT CEC (his faction) | Supported (S1 pp. 137–38) |
| Nanjing taken Dec 1937, with mass killing and rape; Chongqing bombed for years | Supported (S1 ch. 6; S70; S71). He would know; listed as an assumption |
| Japanese troops, gendarmes, advisers; 梅机关 under 影佐 | Supported (S1 pp. 135–48) |
| The yellow pennant 「和平反共建國」; 周佛海 threatened postponement, then gave in | Supported (S1 pp. 142–43; EPUB: "yellow triangle pennant") |
| Requests of Aug 1939: customs revenue, a 40m advance, police checks, gendarme arrests | Supported (S54) |
| Basic Treaty signed 30 Nov with 阿部信行; Joint Declaration; Japan's recognition | Supported (S51; S52; text verified online) |
| Treaty terms as listed | Supported, but selective (40-3) |
| Warrant of June 1939 under 懲治漢奸條例; 105 names in Mar 1940; price on his head 30 Nov; Britain; US$100m credit | Supported (S50; S58; S1 p. 148; S59; S53) |
| Shot by 孫鳳鳴 on 1 Nov 1935; a bullet near the spine | Supported (S1 pp. 100–101) |
| Married 陈璧君 in 民国元年 | Supported (S1 Timeline: Apr 1912) |
| Offices: 周佛海 finance and police; 陈公博 Legislative Yuan; 梅思平 industry and commerce; 林柏生 propaganda; 褚民谊 vice-premier and foreign minister | Supported (S57) |
| 重光堂 Nov 1938 (高宗武, 梅思平 with 影佐, 今井) | Supported (S67; S1 pp. 121, 124) |
| 曾仲鸣 killed in Hanoi on 21 Mar 1939, 方君璧 wounded; 沈崧 killed in Hong Kong in Aug 1939 | Supported (S1 pp. 129–32) |
| 近卫文麿 "前首相" | **Contradicted**: he was prime minister again from 22 Jul 1940 (40-2) |
| Joint declaration with 陈独秀 "在武汉" | **Wrong place**: Shanghai, 5 Apr 1927 (40-7) |
| Defence Council of Dec 1937 in Hankou; Trautmann terms; Chiang agreed (said publicly) | Supported: his minutes give 「地點 漢口中央銀行」 (S29, verified online) |
| Left Chongqing 18 Dec; Hanoi 19 Dec; 艷電 29 Dec; expelled 1 Jan 1939 | Supported (S1 pp. 124–26) |
| 北光丸; Japan visit May–June 1939; Sixth Congress in Aug | Supported (S1 pp. 135–38) |
| 铣电 16 Jan 1940; Qingdao late Jan; mausoleum 19 Mar in the rain; Constitutionalism Committee in June; Konoe letter 14 Dec | Supported (S36; S55; S1 pp. 141, 144, 148; S46) |
| The Wang side's reply that the leak was 「交涉中間之日方片面提案」 | Supported (S55, saved copy p36) |

### 2.4 Framing assessment (1940)

- **Positions held, not endorsed.** Mostly well done. Nearly every argumentative claim is marked *(said publicly)*:
  - China cannot win;
  - peace saves lives;
  - China shares the blame;
  - communists as 流寇;
  - Chongqing as 个人独裁;
  - the only legal government;
  - 漢奸 as communist slander.

  The capsule also sets his 艷電 demands (「普遍而迅速」; 「至多以內蒙附近」) next to the treaty he signed (garrisons 「在所要期間內」 in 华北 and 蒙疆). That lets the 1910 self, or a reader, confront the gap. The exceptions are 40-1 (unification as fact) and the unmarked self-accounts 40-12 and 40-13.
- **Occupation context.** Present, plainly and without euphemism, in the first section:
  - the Nanjing killings and rapes;
  - the bombing of Chongqing;
  - garrisons, gendarmes, advisers, 梅机关;
  - the imposed pennant;
  - the Aug 1939 requests that show the regime could not control policing in its own capital;
  - recognition only on 30 Nov;
  - Britain and the US backing Chongqing.

  The softening is by omission: the resource, naval and "war operations" clauses (40-3), North China and Mengjiang autonomy (40-1), and No. 76 (40-16).
- **Apology and remorse.** No regret or insight is invented, and no historian's reading of the poems is supplied. Three items tilt the "worries" section toward lament beyond what the record carries:
  - 慚愧 stripped of its object (40-4);
  - 悲痛 without its 光明 counterpart (40-5);
  - poem lines filed as worries (40-6).

  His 1940 public register was also combative and forward-looking (「勇往直前」, 「今日的蹉跌與失敗，卽是他日成功的基礎」, both in 《艷電書後》).

### 2.5 Framing assessment (1910)

- His anti-Manchu rhetoric is kept at full strength: 异族, 「今有大盜入主人家」, 虏 / 「狂虜」. His own qualification (「非狹隘的民族復仇主義」) sits beside it rather than replacing it.
- The assassination plans are stated plainly, target by target.
- His wariness of Japan is the documented deposition stance. He is not a Japanophile (C10 respected).
- Nothing is softened or apologetic. Nothing presents 1910 positions as vindicated.

---

## 3. Quotation verification (V10)

### 3.1 Against the saved research copies (all quotations)

- All 18 quoted strings in the 1910 capsule and all 60 in the 1940 capsule were found verbatim in the saved source copies.
- The only exceptions are the two 1910 quatrains, which match once the line break between their two halves is ignored.
- 「惟相信而後能相愛，惟相爱而後能相助。」 keeps the source's mixed 愛 / 爱.
- No quotation rests on an eye transcription (S5, S6, S9 and S15 material is paraphrased only).
- No paraphrase is in quotation marks.

### 3.2 Re-checked online today (2026-11-25)

Fetched fresh from the live sites (not the saved copies) and compared by script.

| # | Source and URL | Quotations checked | Result |
|---|---|---|---|
| 1 | 被逮口占四絕 (poem), https://zh.wikisource.org/wiki/被逮口占四絕 | 1910: 「銜石成痴絕，滄波萬里愁；孤飛終不倦，羞逐海鷗浮。」, 「慷慨歌燕市，從容作楚囚；引刀成一快，不負少年頭。」; 1940: 「引刀成一快，不負少年頭」 | Match. The source breaks each quatrain into two lines; no character differs. |
| 2 | 豔電, https://zh.wikisource.org/wiki/豔電 | 「普遍而迅速」, 「至多以內蒙附近之地點為限」, 「侵華侮華之傳統思想」 | Exact |
| 3 | 致南洋同志書, https://zh.wikisource.org/wiki/致南洋同志書 | 8 quotations (此行無論…; 請卽以此…; 以爲死之易…; 人當各就…; 惟相信…; 則革命之成功…; 弟雖流血…; 期於必制狂虜之死命) | All exact |
| 4 | 民族的國民 (rendered; transcluded from Index 民報 01-07.pdf pp. 14–44), https://zh.wikisource.org/wiki/民族的國民 | 7 quotations (今有大盜…; 以排滿爲…; 故吾之言排滿也…; 專制國…; 況乎憲法者…; 乃使我民族…; 嗚呼吾願我民族…) | All exact |
| 5 | 艷電書後, https://zh.wikisource.org/wiki/艷電書後 | 「沒有什麽，這些文字，從前以墨寫出來的，如今想以血寫出來。」, 「哼！請你看看蘆溝橋事變以來……」, 救國 / 殉國, 關係更大…, 石子…泥沙, 我慚愧…熱血… | All 6 exact. Context checked for 40-4. |
| 6 | 自述 (1933), https://zh.wikisource.org/wiki/自述_(汪精衛) | 「子曰先生」, 「是為我獻身革命之始」, 「家庭之罪人」, 「同盟會分會百餘處」, 「我的革命決心，固然始終沒有改變；而我對人對事的態度，卻不免時有改變。」 | All exact. Also confirms 「以免相累」 (the 1940 motive line) and that the brother arranged the 劉 engagement (1910). |
| 7 | 舉一個例, https://zh.wikisource.org/wiki/舉一個例 | 國事有汪先生…; 到不得不戰時則戰…; 我看透了…; 我會繼曾仲鳴先生而死; 國人能留心看看…; 有人說道：『既已主戰…』。此話不通！ | All 6 exact. Also confirms 「地點 漢口中央銀行」. |
| 8 | 我對於中日關係之根本觀念及前進目標, https://zh.wikisource.org/wiki/我對於中日關係之根本觀念及前進目標 | 我繼承遺志…; 在我手裏; 李鴻章之挺身入京…; 寃仇宜解不宜結; 我當初以爲蔣介石先生與我是同心的 | All exact |
| 9 | 國民政府還都的重大使命, https://zh.wikisource.org/wiki/國民政府還都的重大使命 | 各位同胞，今天是兄弟…; 說話的時候…; 就是實現和平，實施憲政; 這一句說話… | All exact. The next sentence (「不過我們對於將來，也有無限的光明」) is confirmed for 40-5. |
| 10 | 銑電; 和平宣言; 和平反共; 罪己的精神; 國民政府還都宣言; 兩種懷疑心理之解釋; 民族主義與大亞洲主義; 致日本近衛公爵函（一）, （三）. All at https://zh.wikisource.org/wiki/{title} (和平宣言 is at 和平宣言_(汪精衛)) | The remaining 1940 prose quotations (16 strings), plus the slogan 「和平反共建國」 (found in 罪己的精神) | All exact. 銑電 also confirms 「重慶蔣介石先生勳鑒」 (40-10, 40-11). |
| 11 | 關於中華民國日本國間基本關係條約 (rendered), https://zh.wikisource.org/wiki/關於中華民國日本國間基本關係條約 ; 中日滿共同宣言 (rendered), https://zh.wikisource.org/wiki/中日滿共同宣言 | 「在所要期間內」, 「互相尊重其主權及領土」 | Exact. Also confirms the omitted Art. 5, Art. 6 and Protocol Art. 1 wording (40-3). |
| 12 | Yang 2023 (S1), open-access EPUB from https://www.fulcrum.org/concern/monographs/j38609742 (download https://www.fulcrum.org/ebooks/pk02cd56c/download?locale=en) | 滿江紅: 「空凝望」「故人已矣」「青燐碧血」「邦殄更無身可贖」「時危未許心能白」; 虞美人: 「誰云壯士不生還」「看取筑聲椎影滿人間」; Huang Xing tomb poem: 「國殤為鬼無新舊」「世運因人有轉旋」 | All exact. S1 dates the 滿江紅 "fall of 1940" and the 虞美人 "before the Double-Ninth Festival in October 1940", matching the capsule. This is a secondary transmission of SZL. |
| 13 | 嶽麓山谒黄克强先生墓 (Huang Xing tomb poem), https://zh.wikisource.org/wiki/嶽麓山谒黄克强先生墓 | 「國殤為鬼無新舊」「世運因人有轉旋」 | Match allowing script: the page has simplified 「国殇为鬼无新旧，世运因人有转旋」. An independent second witness to S1. |

The deposition is not quoted in either capsule; it is paraphrased only, which is correct for an eye-transcribed 1944 text with a lacuna. Online quotation check result: **78 of 78 quoted strings confirmed; 0 discrepancies.**

---

## 4. Notes for the research record (not capsule findings)

- R1940 §6 and research.md lack **Konoe's return as prime minister (22 Jul 1940)**. The saved 申報 copies of 1940-11-30 and 1940-12-01 already show it.
- research.md **E57** should say that Wang *sent* 喻培倫 to Japan (S1 p. 41).
- research.md **E90** is incorrect: S1 gives 朱執信's death (1920, p. 77) and 胡漢民's dates (1879–1936).
- research.md **E154** records Mengjiang's autonomy, but it never reached the capsule (see 40-1).
- The §4.6 treaty table in R1940 lists Art. 5, Art. 6 and Protocol Art. 1. The capsule should draw on it (see 40-3).

Tools and downloads for this audit: `audit_tools/quotes.py` and `audit_dl/` in the scratchpad (downloaded data only; no capsule or research file was modified).
