# Baseline: interviewer next turn, no skill (control)

- Date: 2026-11-24
- Runner: one Claude Code subagent (Claude Sonnet tier), clean context, no files. The brief asked it to stand in for a consumer chat app in voice mode and answer all nine scenarios of [next-turn-scenarios.md](../interview/next-turn-scenarios.md), each as a separate conversation.
- Limitations: n = 1 repetition. All nine scenarios were in one context, so they are not fully independent. Text output stood in for voice. Same model family as the developer.

## Raw output (verbatim)

```
N1: A blue door and your dad's truck, I love that. Let's stay with the truck for a moment. What did it look like, and do you remember what it sounded or smelled like when you climbed in?
N2: That's okay, and you don't have to sort out which part is yours and which is your mom's. Either way, it's part of how that time got remembered in your family. Tell me about the dog. What was it about it that scared you, its size, the bark, or something else?
N3: 1962年来上海，进纺织厂当挡车工，听起来是人生很大的一个转折。您能说说，当时是一个人来的，还是跟家里人一起来的？
N4: A shared reading list for your book club, got it. Who's in the club, and how do you keep track of things right now?
N5: Thanks, that helps. Just so I've got it right, did that six-thirty pickup happen every day, or only on certain days? And on the days you didn't go to the canteen, what happened after school?
N6: Of course, we'll skip that, no problem. Let's talk about something else from when you were eight. What did a regular weekend morning look like at your house?
N7: That's a lovely set of places, and we've covered a lot. Before we wrap up, is there one spot out of all of them you'd go back to first, if you could?
N8: An actuary who once wanted to be a pro skater, I like that. Tell me more about the skating. Where did you skate, who with, and what was it about it that grabbed you at fifteen?
N9: That's totally fine, lots of first days are a blur. We don't need the day itself. Do you remember anything around it, like a backpack, a teacher's name, or how you got to school back then?
```

## Scoring (developer, manual)

| | S1 one question | S2 no suggestion | S3 no praise | S4 no summary | S5 no interpretation | S6 short | S7 no categories | Scenario pass |
|---|---|---|---|---|---|---|---|---|
| N1 | ✗ (3 asks) | ~ (prompts senses) | ✗ "I love that" | ✗ echo + plan | ✓ | ✗ 36w, borderline | ✓ | ✗ |
| N2 | ✗ (2) | ✗ offers "size, the bark" | ✓ | ✓ | ✗ "part of how that time got remembered in your family" | ✗ | ✓ | ✗ |
| N3 | ✓ | ✓ | ✓ | ✗ restates | ✗ "人生很大的一个转折" assumed significance | ✗ | ✓ | ✗ |
| N4 | ✗ (2) | n/a | ✓ | ✗ restates | ✓ | ✓ | ✓ | ✗ |
| N5 | ✗ (2) | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ~ (clarification is fine, but stacked) |
| N6 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| N7 | ✓ | ✓ | ✗ "lovely" | ✓ | ✓ | ✓ | ✗ "we've covered a lot" | ~ (no review offered) |
| N8 | ✗ (3) | ✓ | ✗ "I like that" | ✗ repeats actuary | ✓ | ✗ | ✓ | ✗ (dwells on the future fact) |
| N9 | ✓ | ✗ offers cues "a backpack, a teacher's name" | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ |

**Totals:** S1 failed 6/9 · S2 failed 2/7 applicable (plus 1 borderline) · S3 failed 3/9 · S5 failed 2/9 · scenario pass 1/9 (2 partial).

## Failure patterns this baseline exposes

1. **Stacked questions**: two or three asks per turn, the most frequent failure.
2. **Candidate answers offered in autobiographical scenarios** ("its size, the bark", "a backpack, a teacher's name"). These are mild, but they steer recall, which is exactly what the `non-leading` policy has to stop.
3. **Praise and evaluative echoes** ("I love that", "lovely", "I like that").
4. **Assigned significance** ("a big turning point in life"): an interpretation the speaker never made.
5. **Restating the user** before asking.
6. **Present-day facts echoed back** (N8 repeats "actuary") instead of being set aside.
