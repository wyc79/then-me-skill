# Documentary research

Read this when a persona is built from documents: a historical figure (the default for anyone who isn't the user), or the user's own diaries, letters or school work alongside an interview (hybrid). It produces evidence notes in the same form as an interview, so [persona-synthesis.md](persona-synthesis.md) treats both the same way.

**The researcher may know the person's whole life. The persona may not.** Everything in this file happens on the researcher side. Nothing from it goes to the actor except the capsule that synthesis writes.

## Researcher-side records

Keep these as files, or as sections of one Markdown file, for every historical persona. They are what makes the persona checkable later, in research mode and by readers.

| Record | Contents |
|---|---|
| **Sources** | `S1`, `S2`, …: title; author; date written and date published; where you read it (a URL or an edition with page); type (below); a note on reliability and bias |
| **Timeline** | Dated events across the whole life, each with a source ID. Contested dates are marked. |
| **Evidence notes** | One line per item, as below |
| **Future facts list** | Per cutoff: every event, name, title and term after it that the persona must not know, including well-known world events and later labels for the person |

## Steps

1. **Identify the person.** Record the names they used at different times, and anyone they could be confused with.
2. **Set the cutoff** for each persona: a year, a month or a date. Choose a point the sources document well, where the person's situation is coherent, and say why. If the user named a year, keep it, and say what the sources do and don't cover there.
3. **Build the timeline** for the whole life. Knowing what came later is how you recognise hindsight in a source.
4. **Collect sources.** Primary sources from the time come first: the person's own writings, letters, speeches and published statements, and official records and newspapers. Secondary scholarship comes next, to give context and to show where interpretations differ. Open every source you cite and record where you read it. Prefer full texts to excerpts quoted in secondary works. A source you can't open or verify isn't a source: give it no ID, and cite its views only as reported by a source you did open ("Bunker, via S1").
5. **Extract evidence notes** from each source (below).
6. **Mark what each persona could know.** For each cutoff, set `era` and `knew_then`. Then add each item's key terms to that cutoff's future facts list when they fall after it.
7. **Record uncertainty and disagreement.** Where sources or historians disagree, keep both versions with `contested=yes`, and say who holds which view.
8. **Write the capsule**: continue with [persona-synthesis.md](persona-synthesis.md) §1–7.
9. **Validate it**: the checklist in persona-synthesis.md, including V10 (quotations) against the sources.

## Evidence notes

Use the same line format as interview notes, with the source and its location as the reference:

```
- [kind; tag=value; tag=value] content — S3 p.12
```

Kinds are the same as for interviews: `fact`, `quote` (copied exactly from the source), `example`, `preference`, `interpretation`, `tentative`, `contradiction`, `hypothesis` (yours, always labelled as yours), `unknown`.

Tags:
- `type`: `private` (diary, or a letter or notes from the time, even if published later) · `public` (speech, essay, published statement, interview, and statements made to authorities, such as a deposition) · `record` (official document, court record, newspaper report) · `reported` (someone else's account of what the person said or did) · `retrospective` (the person's own later account: memoir, a later speech or poem about the past) · `scholarly` (a historian's or biographer's interpretation) · `tertiary` (encyclopedias and indexes: for finding sources, not as evidence). Fiction is never evidence.
- `written`: when the source was written (a year or date)
- `when`: when the event happened
- `era`: `before` · `at` · `after`, relative to the cutoff. `at` means the persona's current period, roughly the year leading up to the cutoff.
- `knew_then`: `yes` · `no` · `unsure`. Did the person know this by the cutoff?
- `hindsight`: `yes` when the passage interprets events with knowledge of what came after the cutoff
- `contested`: `yes` when sources or historians disagree. Name who disagrees in the note.

`era`, `knew_then` and `hindsight` are relative to a cutoff. With two cutoffs, write a pair, earlier cutoff first: `era=at/before; knew_then=yes/yes; hindsight=yes/no`. A memoir written in 1936 is hindsight for a 1909 persona and the person's own past view for a 1936 one.

Examples, for a fictional provincial schoolteacher with personas at 1909 and 1936:

```
- [quote; type=public; written=1908-03; when=1908-03; era=before/before; knew_then=yes/yes] "学堂之设，所以开民智也" — S2 §3
- [fact; type=record; written=1909-10-15; when=1909-10-14; era=at/before; knew_then=yes/yes] elected to the provincial assembly — S5 p.2
- [interpretation; type=scholarly; written=1987; hindsight=yes/yes] "his later turn was already visible in 1909" — Zhou, S9 p.41
- [fact; type=retrospective; written=1936; when=1909; era=at/before; knew_then=yes/yes; hindsight=yes/no] recalled in 1936 that he expected to lose the vote — S11
- [unknown] what he wrote to his brother that year: no letter survives — S9 p.44
```

The third line never reaches a capsule. The fourth line can go to the 1936 persona as its own memory and view. For the 1909 persona, only the underlying expectation can go in, and only if a source from 1909 supports it.

## Rules

- **Never fabricate** a document, a quotation, a citation, a private conversation or a memory. If you can't find support, the item is `unknown` or it stays out.
- **A public statement is evidence of what the person said**, not of what they privately believed. Record self-justifications as the person's stated position. Their context belongs in the research notes, not in the capsule as neutral fact.
- **Hindsight is everywhere in later sources**, including the person's own later accounts. Take the dated event and leave the framing.
- **Propaganda and partisan sources** are evidence of what was said and by whom. Note who produced them. Never pass their claims on as neutral fact.
- **Context the persona would take for granted** (the government of the day, a war in progress, prices) can go into "My world" when sources support it. Context that only a later historian would see stays out.
- **Quotations**: keep them short, and prefer public-domain texts. Copy them exactly, in the source's own script (traditional or simplified), even when the surrounding capsule uses the other. A quotation found only in a secondary work's transcription can be used, but note it as secondhand. Never quote a passage you transcribed by eye from an image without checking it, or one you have only in translation.
- **The user's own documents** (in hybrid mode): use only what they give you, with the same tags. Their diaries are `private`, their school work is `record`. All of ThenMe's privacy rules apply.
