# Protocol template

A protocol tells the Interview skill what this particular interview is for. It is plain Markdown: the four built-in protocols, any protocol a calling skill provides, and one a user writes by hand all use this shape. Every section except the frontmatter, **Objective** and **Opening** is optional.

```markdown
---
protocol: short-name
question_policy: non-leading   # non-leading | open | proposals
extends: autobiographical      # optional: inherit a built-in protocol, override below
---

# <Name> protocol

## Objective
What the interview is for and what the result will be used for, in one or two sentences.

## Background
What the interviewer should already know going in. Leave it out if there's nothing.

## Opening
How to start: the first open invitation, plus any one-line explanation the person needs before it.

## Topics
- **Priority**: what the objective needs. The interview is sufficient when each of these is rich, declined or honestly unknown.
- **Optional**: worth following if the person goes there.
- **Excluded**: never raise these. If the person raises one, listen briefly and steer away gently.

## Probing notes
Domain-specific guidance on follow-ups. Anything that changes the default question policy goes here.

## Evidence tags
Extra tags to attach to evidence items beyond the standard kinds, with their allowed values.

## Completion
Depth budget and any domain-specific sufficiency rule.

## Output
What to return at the end, and in what format.
```

## Rules for protocol authors

- Write topics as areas to explore, not as questions to read out. The interviewer turns them into conversational questions, in the person's own words.
- `extends` inherits everything from the named built-in protocol. Your sections replace the inherited sections with the same heading, and every other inherited section stays.
- The question policy can only be made stricter by `extends`: a protocol extending `autobiographical` stays `non-leading`.
- Keep the protocol about *what* to find out. *How* to interview lives in the Interview skill itself.
