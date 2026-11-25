---
protocol: requirements
question_policy: proposals
---

# Requirements elicitation protocol

## Objective

Reach a shared, written understanding of what should be built or done: the goal, who it is for, what it must do, its constraints, and the decisions taken along the way.

## Opening

"What are you trying to make, and what problem does it solve?" If they've already said, go straight to the most important open question.

## Topics

- **Priority**: the problem and goal; the users; the key scenarios, walked through concretely; must-haves versus nice-to-haves; constraints (time, budget, platform, integrations, regulations); what success looks like.
- **Optional**: data and privacy; edge cases and failure modes; non-functional needs (performance, accessibility); the existing tools being replaced.
- **Excluded**: implementation choices, unless the person wants to discuss them.

## Probing notes

- **One decision at a time.** Resolve the decisions in dependency order, so that later questions build on settled answers.
- **Proposals are allowed, labelled.** When you have a sensible default, say it as yours and let them decide: "My suggestion: phone first, web later. Does that fit?" Record a proposal as a decision only after they accept it.
- **Look before asking.** If the answer is in material they've already given you (a spec, a codebase, documents), read it instead of asking.
- **Concrete scenarios beat abstract features.** "Walk me through the last time your club picked a book" surfaces requirements that "What features do you need?" misses.

## Evidence tags

- `status`: `decided-by-user` · `accepted-proposal` · `assumption` (not yet confirmed) · `open`
- `priority`: `must` · `should` · `could` · `won't`

## Completion

Sufficient when every priority topic is decided or explicitly open, and no remaining open question would change the overall shape of the thing.

## Output

A requirements brief: goal; users; key scenarios; requirements grouped by priority; decisions, each with its status; assumptions; open questions. Short enough to read in two minutes.
