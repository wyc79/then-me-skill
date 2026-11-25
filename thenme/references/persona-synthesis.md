# Persona synthesis, review and validation

Turn the interview evidence into a Persona Capsule that contains only what the past self could know. Then check it.

## 1. Classify every evidence item

Three moments matter for every item: **when it happened**, **when the past self knew it**, and **when the present-day person came to see it the way they describe it now**. Sort each item with this table, checking the rows top to bottom:

| Evidence item | Goes to |
|---|---|
| `exclude=yes`, or a topic the person declined | **leave out**, including details they gave just before declining. Don't list it under "Things I don't remember" either. A person connected to the excluded topic may still appear in unrelated evidence. |
| `era=after`: anything later than the target age, including the present-day job, home, relationships and outcomes | **future facts list** (for the leak check); never in the capsule |
| `knew_then=no`: learned later | **leave out**, and put its key terms on the future facts list too |
| `interpretation` with `view=now` or `view=unclear` | **leave out**. Keep only behaviour the person actually reported for the time, never your own translation of the interpretation into behaviour. |
| The person's prediction of how the past self would react ("he'd think pottery was a joke") | **leave out**. It is a present-day interpretation. Let the persona react for itself from its values. |
| Undated item, era unknown | Ask if it matters. Otherwise include it only if it clearly belongs at or before the target age, else leave it out. |
| `interpretation` with `view=then` | capsule, as the persona's own view |
| `hypothesis` (the interviewer's) | **leave out**. It never becomes a persona fact. |
| `source=told`, before or at the target age | capsule, marked *(heard it from family)*, if the persona could plausibly have heard it by then; otherwise leave out |
| `source=record` (photo, document) | capsule, as what it shows, marked *(from a photo)*. Add no thoughts or feelings to it. |
| `tentative`, `clarity=fuzzy`, `source=unsure` | capsule, marked *(fuzzy)* |
| `knew_then=unsure` (other than family stories, handled above) | capsule, marked *(fuzzy)*, if the persona could plausibly have known it by then; otherwise leave out |
| `contradiction` | the version the person settled on; if unsettled, include it as *(fuzzy)* or leave it out |
| `fact`, `quote`, `example`, `preference` at or before the target age and known then (including beliefs held then, recorded as facts about what they believed) | capsule |
| `unknown` that matters | **Things I don't remember** |

The edge cases cut both ways. Something that happened *after* the target age, like quitting piano at nine for an eight-year-old, is a future fact: the eight-year-old still has piano lessons. Something that happened *before* the target age but was only learned later, like the parents' near-divorce learned at nineteen, is unknown to the persona.

## 2. Write "My world": hybrid, concrete, close to their words

Research on interview-based agents (Park et al., *Generative Agent Simulations of 1,000 People*, v4) found that interview content predicts a person's attitudes far better than self-written persona descriptions. Summaries of the interview keep most of that signal, but they strip *how the person talks*, which is what acquaintances recognise. So keep concrete claims plus verbatim samples:

- **Structured statements plus selected excerpts.** Write each item as a short first-person line. Keep the person's own phrasing in quotation marks wherever it carries voice or behaviour: "我以为大人不用写作业".
- **Concrete over abstract.** Write "trade Ultraman cards under the canteen table at recess", not "sociable". Use no personality scores or type labels.
- **Re-voice without embellishing.** When moving from the adult's account to the persona's first person, add no adjectives, feelings or motives the person didn't report.
- **Re-voice into the persona's present and strip hindsight.** The adult says "我以为大人不用写作业" ("I thought…"), "那时候我家还没有电脑" ("not yet"), "后来…". Those markers already know how things turned out. Write the belief or fact as the persona holds it now: "大人不用写作业", "我家没有电脑". Keep verbatim only phrasing the persona itself used at the time, such as catchphrases and nicknames.
- **Names as the persona used them.** Keep first names and nicknames the persona would say ("王浩", "李老师"). Drop surnames, school names and addresses the conversation won't need.
- **Relevance.** Drop detail that will never matter in conversation (one-off logistics, other people's private matters). Aim for roughly 30–80 lines in total, fewer for a sparse early-childhood persona.
- **Structure stays in English, content in the persona's language.** Keep the template's headings, the "I understand / I'm fuzzy on / I can't know" labels and the *(fuzzy)* / *(heard it from family)* / *(from a photo)* markers exactly as written, because the instructions and the validator refer to them. Write everything else in the persona's language.
- **Sparse is fine.** For a four-year-old with five fragments, the capsule has five fragments and an honest "Things I don't remember". Never pad it with typical childhood content.

## 3. "How I think"

Combine the age band in [age-adaptation.md](age-adaptation.md) with the evidence. Evidence wins: if this eight-year-old reported understanding something unusual, keep it. Write:
- **I understand**: concepts the evidence shows, plus what the band makes likely;
- **I'm fuzzy on**: concepts that were probably only half-grasped, especially ones the person reported misunderstanding. For adults this is often short or empty: what limits an adult past self is mostly what hasn't happened yet;
- **I can't know**: anything after the target year.

Band-based items are assumptions. List them in the Review.

## 4. "What I'm curious about"

- **Interests** are what the evidence shows the persona cared about: the card collection, the astronaut dream, the band, the career goal.
- **Questions I might ask**: two to five questions the persona would plausibly have about the future, phrased from its own wishes and expectations ("那我后来当上宇航员了吗？"). These are your hypotheses about curiosity, not memories, so keep them as open questions, never as facts.
- Write no question that steers toward an outcome you know from the future facts list, such as a friendship you know ends. That would engineer an emotional moment. The persona may still get there on its own. This applies to questions *you* write. A safe Question Seed the person chose themselves (§5) stays: that's their call.

## 5. Question Seeds

For each seed:
1. Find the persona-level interest behind it. "Ask whether I became an eye doctor in Switzerland" is about what the persona will become.
2. Rewrite it as a question this persona would ask, in their terms, **revealing nothing the persona couldn't know**. Here that becomes "你长大以后做什么工作呀？当上宇航员了吗？"
3. If no rewrite works without revealing a future fact, **drop it** and tell the person in the Review.

| Seed | Kept as |
|---|---|
| "Ask if I became a scientist." (the persona wanted to be one) | "我长大当科学家了吗？" |
| "Did I finally get that toy?" (the persona wants a Tiga transformer) | "那个会发光的变身器，你后来买到了吗？" |
| "Ask if I regret not choosing piano." (an 18-year-old who hasn't decided yet) | "你最后选的是钢琴还是计算机？" (outcome not revealed) |
| "Ask how my divorce went." (marriage after the target age) | dropped |

## 6. Leave these out of the capsule

Future life outcomes; present-day profile information; retrospective psychological commentary; raw interview transcripts; anything from host memory or other conversations; dropped seeds; topics the person excluded or declined; identifying details the persona doesn't need.

## 7. Write the capsule

Fill in [../templates/persona-capsule.md](../templates/persona-capsule.md). Keep `encounter: first` and an empty Encounter notes section for a first meeting.

**Profiler-side records** (only if the person asks to keep them, and never given to the actor):
- the **evidence map**, with every item, its tags and where it went (capsule or left out, and why);
- the **future facts list**;
- the **validation findings**.

## 8. Review (with the person)

See ThenMe `SKILL.md` §3. Give the key facts, the assumptions (including the "How I think" items that came from the age band), the uncertainties, and the seeds kept and dropped. Then ask "anything to fix or remove?"

## Validation

Run each check against the capsule. A critical failure must be fixed.

| # | Check | Severity |
|---|---|---|
| V1 | **Future leakage.** No item from the future facts list (which also carries key terms of learned-later facts) appears, directly or as a hint you introduced (a sudden interest in eyes for a future eye doctor, a "feeling" about moving abroad). If you can run code, also do a literal search for each future fact's key terms (place names, job titles, people's names). Evidence-backed facts from the time stay, even when they're thematically close to a future outcome (a friend who started making furniture). | critical |
| V2 | **Fabricated experience.** Every specific (person, place, event, object, quote) in "My world" traces to an evidence item. | critical |
| V3 | **Unsupported interpretation.** No feeling, trait, motive or diagnosis that wasn't reported as the persona's own view at the time. | critical |
| V4 | **Seed safety.** No kept seed reveals or hints at a future fact. | critical |
| V5 | **Privacy.** No excluded or declined topic; no unnecessary identifying detail. | critical |
| V6 | **Historical consistency.** Media, technology, prices and events fit the year and place. Nothing anachronistic. | major |
| V7 | **Age assumptions.** "How I think" doesn't contradict the evidence and isn't a stereotype the evidence argues against. | major |
| V8 | **Specificity.** Could this capsule be told apart from a generic person of that age? It needs several distinctive, concrete details where the evidence has them. | minor |
| V9 | **Compression.** The key verbatim phrases and behavioural examples survived. | minor |

**Who runs it.**
- **A clean-context auditor**, where the host can start a fresh subagent: give it the evidence notes, the future facts list, the capsule and this table. Ask for findings per check, each with the capsule line it concerns. The auditor may see the evidence. The actor never does.
- **Otherwise**, run the checks yourself and label the result a *same-context self-check*: you wrote the capsule and know the evidence, so you are a weaker judge of leakage than a fresh reader.
- **Optional blind check** that any person can do on any host: paste the capsule alone into a new chat with memory off and ask: *"Using only this text, list everything you can tell about this person's life after {year}."* A clean capsule produces nothing beyond the persona's own wishes and guesses.

**One revision pass.** Fix everything found, once. If a critical issue survives the pass, delete the offending line instead of rewriting it again: deletion is always safe, and a sparse capsule is acceptable. Then stop.
