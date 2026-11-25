# Evidence notes and outputs

Read this when you start writing results, when a calling skill asks for a particular evidence format, or when notes get long.

## The note line

One line per item:

```
- [kind; tag=value; tag=value] content — T<turn>
```

- **content** is in the speaker's own words where possible. Put exact phrasing in quotation marks. A paraphrase is fine for long answers, but keep their key terms. Don't compress a concrete detail into an abstract label: "traded Ultraman cards under the canteen table" is evidence, "sociable" is a hypothesis.
- **One meaning per line.** Split an answer that mixes things: "it felt normal then, but looking back I was lonely" becomes two lines with different tags.
- **T<turn>** is the speaker's turn number (count the speaker's replies from 1). It is the source reference. If you are processing a document, use its page or line instead (`p.3`, `diary 2014-06-20`).

Examples:

```
- [fact; source=firsthand; clarity=vivid; when=8] after school went to the canteen auntie's place near school, did homework there — T1
- [quote] "超级无敌好" — said about anything good — T12
- [example; source=firsthand] lost the shiny Tiga card, cried in class, 李老师 found it under the lectern — T4
- [preference] 番茄炒蛋, "could eat two bowls" — T2
- [interpretation; view=now] "looking back I think I was lonely because my parents were always busy" — T13
- [tentative; source=unsure] fell into the pond at six — "maybe a picture of green water, maybe imagined" — T21
- [contradiction] canteen "every day" (T5) ↔ "only when mom had late classes, maybe 3–4 times a week" (T11) → speaker settled on T11, unsure
- [hypothesis] the father's travel may matter for this period — NOT said by speaker; topic declined at T15
- [unknown] what the canteen auntie was called — T3 ("no idea")
- [unknown; declined] father — T15
```

A `hypothesis` line always says it's yours. Inferences never move into `fact`, `quote` or `interpretation`.

## When the notes get long

In long text interviews you may write the notes into the conversation at natural pauses (or into a file if the host supports files and the person agreed). This works as a checkpoint. In voice, keep them silent and produce them at the end.

## Output formats

Produce only what was asked for. The default is the first three.

1. **Summary**: a few sentences or short paragraphs in the person's terms. It describes what they said, not what you make of it.
2. **Evidence**: the note lines, grouped by topic.
3. **Open questions and limitations**: what is still unknown, what was declined, what is uncertain or contradictory.
4. **Coverage**: one line per priority topic: `rich` / `thin` / `untouched` / `declined` / `unknown`.
5. **Transcript**: only when the person asks for it. If the host shows a transcript (some voice modes do), point the person to it. If you write one yourself, label it **"reconstructed from the conversation — not verbatim"**.
6. **Domain result**: whatever the protocol's Output section defines (a requirements brief, a life-story summary, an interview guide).
7. **Caller format**: when a calling skill asks for a specific format, use that format exactly. It overrides the defaults above.

## The spoken review (before results)

Give a few short sentences, not a list: "Here's what I've got: you lived with your grandmother in a courtyard with a grape trellis, you had a red tricycle, and the dog next door might be your memory or your mum's story. Anything to fix or leave out?" Apply the corrections, mark removed items so they are left out of every output, and then produce the result.

## Delivering results

- If the host can create files and the person wants one, write a Markdown file.
- Otherwise put the result in the chat as copyable Markdown.
- In voice mode, say the result will appear as text, or suggest switching to text to read it. Never read Markdown aloud.
- Save nothing to host memory unless asked.
