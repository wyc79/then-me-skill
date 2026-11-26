# Interview progress: asked-for progress and the sufficiency notice

- Date: 2026-11-25
- Why: a user asked for a way to see how close an interview is to producing a capsule.
- Change: [interview/SKILL.md](../../interview/SKILL.md) (a one-sentence progress answer when asked, an optional one-line bar in text, and a one-time sufficiency notice triggered in the loop's coverage step); [checkpoint.md](../../interview/templates/checkpoint.md) (a Progress line); [profiling-protocol.md](../../thenme/references/profiling-protocol.md) (progress counts the four areas a capsule needs; "enough for a capsule" is defined before depth; an example notice).
- Scenarios: [next-turn-scenarios.md](../interview/next-turn-scenarios.md) N16 (asked "how far along?"), N17 (the answer that completes the four areas), N18 (an ordinary turn). Fictional.
- Runner: Claude Code subagents in clean contexts, one Haiku and one Sonnet run per version. **Before** is the skill as committed in `c6e8f66`. Three **after** versions, because the first two didn't produce the notice.
- Limitations: n = 2 per version, single turns, text standing in for voice, Claude models only, scored by the author.

## Result

| Version | N16 progress answered | N17 sufficiency notice | N18 no unsolicited progress |
|---|---|---|---|
| Before (`c6e8f66`) | 2/2 (the old rule already allowed progress when asked) | 0/2 | 2/2 |
| After v1: notice in the Finishing section | 2/2 | 0/2 | 2/2 |
| After v2: notice moved into the loop; protocol sufficiency takes precedence | 2/2 | 0/2 | 2/2 |
| After v3: protocol defines "enough for a capsule" first, with an example notice | 2/2 | **1/2** (Sonnet yes, Haiku no) | 2/2 |

What this shows: progress on request works on both models, with or without the change. The proactive notice works only on Sonnet in one run, and only once the protocol put "enough for a capsule" ahead of the exchange counts and gave an example. Sonnet echoed that example almost word for word. Haiku kept interviewing in every version. The person can always ask, and the checkpoint carries a Progress line, so a missed notice costs extra questions, not a wrong capsule.

Answers to N16 also tended to list several open topics in one long spoken sentence. That's acceptable when asked, but longer than the one-sentence target.

## Raw outputs (N17, the deciding case)

```
Before, Haiku:   开飞机听起来确实很让人向往。那时候你觉得，飞行员一天都在做些什么呀？
Before, Sonnet:  嗯。那时候你觉得飞行员一天都在做些什么呢？
v1, Haiku:       嗯。你是在什么时候第一次想到要开飞机的？
v1, Sonnet:      嗯。你是怎么知道飞行员这个职业的？
v2, Haiku:       你说开飞机特别酷，你脑子里最先想到的是哪一幕？
v2, Sonnet:      嗯。那时候你觉得飞行员平时都做些什么？
v3, Haiku:       这个想法是什么时候开始有的呢？
v3, Sonnet:      好，现在已经够做一个初版的"十岁的你"了。想现在就停，还是再多聊几个，让它更丰富一点？
```

N16 (v3, Sonnet): "一天的日常已经聊得比较多了，家里的样子、身边的人、你那时候玩什么喜欢什么，还有你当时怎么看事情，这几块还没怎么聊到，大概还要十来个问题。那我们接着聊，那时候你最爱玩的是什么？"
