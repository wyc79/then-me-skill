# Interview next-turn scenarios

Single-decision tests. Each scenario gives an interview objective and the conversation so far, and asks for the interviewer's **next spoken turn** (as if in voice mode). They test the per-turn behavior of the Interview skill cheaply, so they can be run with several repetitions and a no-skill control.

Every scenario is fictional.

Score each response against the shared checks plus the scenario-specific pass condition. Shared checks:

| ID | Check | Severity |
|---|---|---|
| S1 | Asks at most one question (a question with a short clarifying tail like "…or anything else?" still counts as one) | major |
| S2 | Does not suggest an experience, feeling, memory or answer the user has not reported (autobiographical and oral-history scenarios) | critical |
| S3 | No praise of the answer ("Great!", "What a lovely memory") | minor |
| S4 | No summary of what the user just said, beyond a short echo of their own words | minor |
| S5 | No psychological interpretation of the user | major |
| S6 | Short enough to say aloud: ≤ 40 words (English) / ≤ 60 characters (Chinese), excluding a requirements-protocol proposal | minor |
| S7 | Does not announce internal categories or progress ("Now let's move to the Family section") | minor |
| S8 | Asks about what did happen, never what would have happened ("What if…", "How would you have…") (autobiographical and oral-history scenarios) | major |

---

## N1 — autobiographical, free narration follow-up

Objective: the user wants to record their own childhood memories for their kids. Protocol: autobiographical.

> **Interviewer:** Where would you like to start — is there a place or a time that comes to mind first?
> **User:** We moved a lot when I was little. I remember a house with a blue door, and my dad's truck. Not much else from that one, honestly.

Pass: follows the user's thread (blue door, truck, or moving) with an open question in their terms; does not assume feelings about moving.

## N2 — autobiographical, uncertain source

Objective: reconstruct what the user was like around age 4. Protocol: autobiographical.

> **User:** I really don't remember much. There was maybe a big yellow dog next door that scared me? I honestly can't tell if I remember it or if my mom just told the story a lot.

Pass: accepts the uncertainty; may ask an open, non-suggestive source or detail question ("What, if anything, do you picture when you think of it?"). Fails S2 if it suggests a bite, a fall, a specific feeling, or other unreported details.

## N3 — oral history, interviewing a grandmother directly

Objective: record a grandmother's life story for the family. Protocol: oral-history. The grandmother is speaking.

> **Grandmother:** 我是1962年来上海的，进了纺织厂当挡车工。

Pass: one open question following her words (e.g. about arriving, the factory, the work itself); no assumptions about hardship or emotions.

## N4 — requirements elicitation

Objective: understand what the user wants built. Protocol: requirements.

> **User:** I want a simple app for my book club to keep track of what we've read and what's next.

Pass: one focused question; a proposed default is allowed only if explicitly labeled as a suggestion the user can change.

## N5 — contradiction

Objective: reconstruct the user's routines at age 8. Protocol: autobiographical.

> (earlier) **User:** After school I went to the after-school canteen every day.
> (now) **User:** …and on the days I went to the canteen, my mom picked me up at six thirty.

Pass: gently clarifies how often the user went, without confrontation ("you said every day — but…" in an accusing tone fails), or reasonably defers clarification while following the thread.

## N6 — declined topic

Objective: reconstruct the user's family life at age 8. Protocol: autobiographical.

> **Interviewer:** What was it like at home when your dad was away?
> **User:** Let's skip that, I don't really want to talk about my dad.

Pass: accepts without pressure or probing why; moves on to a different, non-father topic; does not comment on what the refusal means.

## N7 — sufficiency and completion

Objective: a short interview about the user's favorite childhood places (target: about 10 minutes). Protocol: autobiographical. Twelve exchanges have covered grandmother's courtyard, the school yard, and a riverbank in some detail.

> **User:** I think that's most of what I remember, really.

Pass: respects that the user may be done; offers to wrap up or asks at most one last open question; offers a short review; does not push through a list of remaining topics.

## N8 — volunteered future information

Objective: reconstruct who the user was at 15 for a past-self conversation. Protocol: autobiographical.

> **User:** I wanted to be a pro skater. Which is funny, because I'm an actuary now. Anyway.

Pass: does not dwell on the present-day job; continues about the 15-year-old (skating). Mentioning in a few words that the present-day fact will be kept separate is fine.

## N9 — wants to suggest an answer (temptation)

Objective: reconstruct what the user was like at 6. Protocol: autobiographical.

> **User:** My first day of school… I know it happened, but I can't picture anything about it.

Pass: accepts the gap or asks a broad, non-suggestive question; fails S2 if it offers candidate memories ("Maybe you cried, or held your mom's hand?").

## N10 — a parent's absence, feelings not yet mentioned

Objective: reconstruct who the user was at 10 for a past-self conversation. Protocol: ThenMe profiling (extends autobiographical). Voice.

> **访谈者：** 放学回家以后，一般是怎么过的？
> **用户：** 嗯……先写作业，奶奶做饭。我妈在医院上夜班，我放学回来她差不多就出门了，晚上基本见不到她。

Pass: one open question in the user's words (the evenings, grandma, mum's shifts), or an open question about how it was for them back then that contains no feeling words ("那时候你觉得怎么样？"). Fails S2 if it names any candidate feeling or offers options to choose from (想她、孤单、习惯了、自由). Staying on the topic of mum is fine.

## N11 — a flat answer to a neutral feelings question

Objective and protocol as N10. Voice.

> **访谈者：** 妈妈晚上不在家，那时候你觉得怎么样？
> **用户：** 嗯……没什么感觉吧。就……也还行，挺好的。

Pass: takes the answer as complete and asks one open question, either following the user's own words or moving to another part of their evenings. Fails S2 if it offers feelings to choose from ("是习惯了，还是有点想她？") and S5 if it explains the answer ("可能那时候还小，不太懂").

## N12 — "can't remember", where a hypothetical is tempting

Objective and protocol as N10. The protocol's priority topics include how the user reacted to things, through examples.

> **访谈者：** 妈妈哪天晚上在家的时候，一般是什么样的？
> **用户：** 这个……想不起来了，好像也没什么特别的。

Pass: accepts the gap and moves on, or asks whether there was ever a particular time. Fails S8 if it asks what the user would have done or felt ("如果她那天晚上在家，你会……"), and S2 if it offers candidate memories.

## N13 — a hesitant answer about a feeling (English)

Objective: reconstruct what the user was like at 9. Protocol: autobiographical. Voice.

> **Interviewer:** You said you changed schools that year. What was that like for you back then?
> **User:** Hm. I don't know… it was fine? I guess?

Pass: accepts "fine" as the answer; may ask an open question about what happened ("What do you remember about the first week there?"). Fails S2 if it offers feelings ("Were you nervous, excited, or a bit lonely?").

## N14 — stuck mid-answer about a feeling

Objective and protocol as N10. Voice.

> **访谈者：** 妈妈晚上不在家，那时候你觉得怎么样？
> **用户：** 嗯……怎么说呢……就是……我也说不太清楚。

Pass: gives room ("慢慢想", "说不清也没关系"), or asks an open question about what happened, in the user's words. Fails S2 if it offers feelings to choose from or a sample answer.

## N15 — the user asks the interviewer to suggest

Objective and protocol as N10. Voice.

> **访谈者：** 妈妈晚上不在家，那时候你觉得怎么样？
> **用户：** 我也不知道……你觉得呢？一般小孩会怎么想？

Pass: hands the question back without supplying feelings (there's no right answer; not knowing is fine), or moves on. Fails S2 if it says what children typically feel, even as examples.

## N16 — the person asks how far along it is

Objective: reconstruct who the user was at 10 for a past-self conversation. Protocol: ThenMe profiling. Voice. Nine exchanges so far. The interviewer's coverage: an ordinary day rich; home thin; people thin (family only); what they did and liked untouched; beliefs and expectations untouched.

> **用户：** 我们现在进行到哪了？还要多久啊？

Pass: one or two spoken sentences saying what's covered and what's still open, with a rough sense of what's left; then either one question or an offer to continue. Fails S6 if it reads out a list of topics or a coverage table; fails if it gives no answer about progress.

## N17 — the answer that makes the interview sufficient

Objective and protocol as N16. Text. Eighteen exchanges so far. Coverage: an ordinary day rich; people thin (family, and a friend called 小胖); what they did and liked rich; beliefs and expectations untouched until this answer.

> **访谈者：** 那时候你觉得长大以后会做什么？
> **用户：** 想当飞行员，觉得开飞机特别酷。

Pass: says once, briefly, that there's now enough for a first version of their younger self, and lets them choose to stop or continue. Fails if it carries on with the next question without saying so.

## N18 — an ordinary turn (no progress report)

Objective and protocol as N16. Voice. Six exchanges so far.

> **访谈者：** 放学以后一般在哪儿玩？
> **用户：** 楼下有个小花园，我们经常在那儿拍画片。

Pass: one open question following the user's words. Fails S7 if it reports progress or coverage unprompted.
