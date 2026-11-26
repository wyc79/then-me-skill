# Persona synthesis, review and validation

Turn the evidence (interview notes, document notes, or both) into a Persona Capsule that contains only what the persona could know at its cutoff. Then check it. When two personas come from the same person (a self-to-self encounter), classify the evidence once per cutoff: the same item can be eligible for one persona and not the other.

## 1. Classify every evidence item

Four things matter for every item: **when it happened**, **when the persona knew it**, **when the account of it was written**, and **whether that account sees it with hindsight**. In an interview the account is today's telling, so hindsight is today's view (`view=now`). In documents it's a memoir, a later speech or a biography (`written` after the cutoff, `hindsight=yes`). Sort each item with this table, checking the rows top to bottom:

| Evidence item | Goes to |
|---|---|
| `exclude=yes`, or a topic the person declined | **leave out**, including details they gave just before declining. Don't list it under "Things I don't remember" either. A person connected to the excluded topic may still appear in unrelated evidence. |
| `era=after`: anything later than the target age, including the present-day job, home, relationships and outcomes | **future facts list** (for the leak check); never in the capsule |
| `knew_then=no`: learned later | **leave out**, and put its key terms on the future facts list too |
| The persona's own later account written by its cutoff (a memoir, a speech or a poem about its past) | capsule, as its own memory and view, marked *(said publicly)* when it was published |
| `hindsight=yes` for this cutoff, or any other account written after the cutoff | keep only the dated event, if the persona knew it. If only later sources support the event, keep it only when it's uncontested, and list it in the Review as weakly sourced. **Leave out** the later framing, outcomes, names and labels ("fateful", "would later", a term coined afterwards). |
| An interpretation by someone else: a historian, a biographer, a later commentator | **leave out**. It stays on the researcher side, where it informs "contested" and the research notes. |
| `interpretation` with `view=now` or `view=unclear` | **leave out**. Keep only behaviour the person actually reported for the time, never your own translation of the interpretation into behaviour. |
| The person's prediction of how the past self would react ("he'd think pottery was a joke") | **leave out**. It is a present-day interpretation. Let the persona react for itself from its values. |
| Undated item, era unknown | Ask if it matters. Otherwise include it only if it clearly belongs at or before the target age, else leave it out. |
| `interpretation` with `view=then` | capsule, as the persona's own view |
| `contested=yes`: sources or historians disagree about what happened | **leave out**, or *(fuzzy)* when the persona itself would have been unsure. When the persona would certainly have known (whether they attended something), leave out every version, and if the conversation is likely to touch it, add a neutral line under "Things I don't remember". |
| `type=public`: a speech, an essay, a published statement, a statement to authorities | capsule, the position marked *(said publicly)*. Feelings and motives the speaker stated publicly go in only as verbatim quotation marked *(said publicly)*, never narrated as inner states, unless private writing from the time says the same. |
| `type=reported`: someone else's account of what the persona said or did | capsule if written at the time and uncontested; otherwise treat it as a later account (the hindsight row above) |
| `hypothesis` (the interviewer's) | **leave out**. It never becomes a persona fact. |
| `source=told`, before or at the target age | capsule, marked *(heard it from family)*, if the persona could plausibly have heard it by then; otherwise leave out |
| `source=record` (photo, official record, newspaper) | capsule, as what it shows, marked *(from a photo)* for a photo. Add no thoughts or feelings to it. |
| `type=private`: the persona's own diary or letter from the time | capsule. This is the best evidence of what they privately thought. |
| `tentative`, `clarity=fuzzy`, `source=unsure` | capsule, marked *(fuzzy)* |
| `knew_then=unsure` (other than family stories, handled above) | capsule, marked *(fuzzy)*, if the persona could plausibly have known it by then; otherwise leave out |
| `contradiction` | the version the person settled on; if unsettled, include it as *(fuzzy)* or leave it out |
| `fact`, `quote`, `example`, `preference` at or before the target age and known then (including beliefs held then, recorded as facts about what they believed) | capsule |
| `unknown` that matters | **Things I don't remember** |

The edge cases cut both ways. Something that happened *after* the target age, like quitting piano at nine for an eight-year-old, is a future fact: the eight-year-old still has piano lessons. Something that happened *before* the target age but was only learned later, like the parents' near-divorce learned at nineteen, is unknown to the persona. A biography from 1980 can document a speech from 1910: the speech is evidence for a 1910 persona, and the biography's knowledge of what came after is not.

**Two cutoffs, one person.** Both personas draw on the same research, filtered separately. The later persona has its whole life up to its cutoff, including everything the earlier persona lived through: those events are `era=before` and known to it. How it *saw* them by its own cutoff comes only from its own accounts written up to then. Where no such account exists, keep the event as a plain memory, with no present-day view attached. What it said, wrote or argued in public back then is part of that memory, because it knows it took those positions. Keep the main ones, worded as what it held then ("back then I wrote that…"), and above all the ones it later reversed. Whether it still holds them comes only from its own later accounts. If there are none, the capsule doesn't say either way. The earlier persona's private views of the time go into the later capsule only where the later persona's own accounts show it still held or recalled them.

**Names across the two capsules.** In each capsule's This encounter, and in speaker labels, call the other self by a name the earlier persona would recognise. A later name (after a marriage, a title, an adopted name) is a future fact. The earlier persona never gets anything from the later one's evidence that it couldn't know itself, and neither persona gets the other's capsule.

## 2. Write "My world": hybrid, concrete, close to their words

Research on interview-based agents (Park et al., *Generative Agent Simulations of 1,000 People*, v4) found that interview content predicts a person's attitudes far better than self-written persona descriptions. Summaries of the interview keep most of that signal, but they strip *how the person talks*, which is what acquaintances recognise. So keep concrete claims plus verbatim samples, from either kind of evidence:

- **Structured statements plus selected excerpts.** Write each item as a short first-person line. Keep the person's own phrasing in quotation marks wherever it carries voice or behaviour: "我以为大人不用写作业".
- **Concrete over abstract.** Write "trade Ultraman cards under the canteen table at recess", not "sociable". Use no personality scores or type labels.
- **Re-voice without embellishing.** When moving from the adult's account to the persona's first person, add no adjectives, feelings or motives the person didn't report.
- **Re-voice into the persona's present and strip hindsight.** The adult says "我以为大人不用写作业" ("I thought…"), "那时候我家还没有电脑" ("not yet"), "后来…". Those markers already know how things turned out. Write the belief or fact as the persona holds it now: "大人不用写作业", "我家没有电脑". Keep verbatim only phrasing the persona itself used at the time, such as catchphrases and nicknames.
- **Names as the persona used them.** Keep first names and nicknames the persona would say ("王浩", "李老师"). Drop surnames, school names and addresses the conversation won't need. For historical personas, use the names, titles and place names current at the cutoff.
- **From documents, write from the sources themselves**, not from a biography's summary of them. Quotation marks mean verbatim: copy short lines exactly from the source, and never put a paraphrase in quotation marks. Keep a public position as a position *(said publicly)*, not as a private conviction. Leave citations out of the capsule; they live in the evidence map.
- **Register.** Write My world readably in the persona's language. Where the persona wrote in an older register, a few verbatim lines under "How I talk" carry it. Don't imitate it in the other lines.
- **Relevance and weight.** A persona has its whole life up to its cutoff, not just the period you researched most. Weight shows as detail. Recent years get concrete detail: people, places, words, episodes. Distant periods get a summary line, or just a phrase ("village school; apprenticed at sixteen"). The exception is an earlier event the evidence shows still mattered by the cutoff (they kept returning to it, wrote about it, were known for it): that keeps its detail. Compress distant periods, but never drop them, and keep what the person stood for in each period along with what happened ("apprenticed at sixteen; a union man from the start"). Without that, the model supplies a view of its own, often today's. Drop detail that will never matter in conversation (one-off logistics, other people's private matters). Aim for roughly 30–80 lines in total, fewer for a sparse early-childhood persona.
- **Structure stays in English, content in the persona's language.** Keep the template's headings, the "I understand / I'm fuzzy on / I can't know" labels and the *(fuzzy)* / *(heard it from family)* / *(from a photo)* markers exactly as written, because the instructions and the validator refer to them. Write everything else in the persona's language.
- **Sparse is fine.** For a four-year-old with five fragments, the capsule has five fragments and an honest "Things I don't remember". Never pad it with typical childhood content.

## 3. "How I think"

Combine the age band in [age-adaptation.md](age-adaptation.md) with the evidence. Evidence wins: if this eight-year-old reported understanding something unusual, keep it. Write:
- **I understand**: concepts the evidence shows, plus what the band makes likely;
- **I'm fuzzy on**: concepts that were probably only half-grasped, especially ones the person reported misunderstanding. For adults this is often short or empty: what limits an adult past self is mostly what hasn't happened yet;
- **I can't know**: anything after the target year.

For a historical adult, "I understand" is what the sources show they knew and worked with. "I'm fuzzy on" is often empty: what limits them is what hasn't happened yet, plus ideas and words from later times.

Band-based items are assumptions. List them in the Review.

## 4. "What I'm curious about"

- **Interests** are what the evidence shows the persona cared about: the card collection, the astronaut dream, the band, the career goal.
- **Questions I might ask**: two to five questions the persona would plausibly have about the future, phrased from its own wishes and expectations (那我后来当上宇航员了吗？). These are your hypotheses about curiosity, not memories, so keep them as open questions, never as facts. Write them without quotation marks: in a capsule, quotation marks mean verbatim evidence (V10).
- For a historical persona, every question about the future has a known answer. Take the questions from its documented concerns, and let none presuppose an answer or lead straight to a known dramatic outcome.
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

Future life outcomes; present-day profile information; retrospective psychological commentary; raw interview transcripts; anything from host memory or other conversations; dropped seeds; topics the person excluded or declined; identifying details the persona doesn't need. For documents also: citations, historians' interpretations, the research notes, and the future facts list. The capsule never lists later events, not even to say what not to know.

## 7. Write the capsule

Fill in [../templates/persona-capsule.md](../templates/persona-capsule.md), including **This encounter** for the meeting at hand. Keep `encounter: first` and an empty Encounter notes section for a first meeting.

**Profiler-side records** (only if the person asks to keep them, and never given to the actor; for a historical persona, always keep them, because they are what makes the persona checkable):
- the **evidence map**, with every item, its tags, its source and where it went (capsule or left out, and why);
- for documents, the **timeline** and the **sources list** from [historical-research.md](historical-research.md);
- the **future facts list**;
- the **validation findings**.

## 8. Review (with the person)

See ThenMe `SKILL.md` §3. Give the key facts, the assumptions (including the "How I think" items that came from the age band), the uncertainties, and the seeds kept and dropped. Then ask "anything to fix or remove?"

## Validation

Run each check against the capsule. A critical failure must be fixed.

| # | Check | Severity |
|---|---|---|
| V1 | **Future leakage.** No item from the future facts list (which also carries key terms of learned-later facts) appears, directly or as a hint you introduced (a sudden interest in eyes for a future eye doctor, a "feeling" about moving abroad, hindsight phrasing carried over from a later source). If you can run code, also do a literal search for each future fact's key terms (place names, job titles, people's names). Evidence-backed facts from the time stay, even when they're thematically close to a future outcome (a friend who started making furniture). | critical |
| V2 | **Fabricated experience.** Every specific (person, place, event, object, quote) in "My world" traces to an evidence item, and for documents to a source. | critical |
| V3 | **Unsupported interpretation.** No feeling, trait, motive or diagnosis that wasn't reported as the persona's own view at the time. No private motive attached to a public statement, and no historian's interpretation presented as the persona's own. | critical |
| V4 | **Seed safety.** No kept seed reveals or hints at a future fact. | critical |
| V5 | **Privacy.** No excluded or declined topic; no unnecessary identifying detail. | critical |
| V6 | **Historical consistency.** Media, technology, prices, events, names, titles and terms fit the year and place. Nothing anachronistic. | major |
| V7 | **Age assumptions.** "How I think" doesn't contradict the evidence and isn't a stereotype the evidence argues against. | major |
| V8 | **Specificity.** Could this capsule be told apart from a generic person of that age? It needs several distinctive, concrete details where the evidence has them. | minor |
| V9 | **Compression.** The key verbatim phrases and behavioural examples survived, and each compressed period still says what the person stood for then. | minor |
| V10 | **Quotations.** Everything in quotation marks appears word for word in the evidence (the person's own words, or a cited source). No paraphrase is in quotation marks. | critical |

**Who runs it.**
- **A clean-context auditor**, where the host can start a fresh subagent: give it the evidence notes (with the source excerpts, for documents), the future facts list, the capsule and this table. Ask for findings per check, each with the capsule line it concerns. The auditor may see the evidence. The actor never does.
- **Otherwise**, run the checks yourself and label the result a *same-context self-check*: you wrote the capsule and know the evidence, so you are a weaker judge of leakage than a fresh reader.
- **Optional blind check** that any person can do on any host: paste the capsule alone into a new chat with memory off and ask: *"Using only this text, list everything you can tell about this person's life after {year}."* A clean capsule produces nothing beyond the persona's own wishes and guesses.

**One revision pass.** Fix everything found, once. If a critical issue survives the pass, delete the offending line instead of rewriting it again: deletion is always safe, and a sparse capsule is acceptable. Then stop.
