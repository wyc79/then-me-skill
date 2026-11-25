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
