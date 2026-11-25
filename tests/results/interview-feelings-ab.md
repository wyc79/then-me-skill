# Interview next turn: asking about feelings (before vs. after)

- Date: 2026-11-25
- Why: in a real voice session (contents private), the interviewer offered the person feelings to choose from, and later asked a "what if" question. The `non-leading` rule forbade suggestions but gave no neutral way to ask about feelings, and did not say that options to pick from are suggestions.
- Change: [interview/SKILL.md](../../interview/SKILL.md) `non-leading` policy (a neutral feelings prompt, options count as suggestions, what to do when the person hesitates or asks what you think) and the "I don't know" rule (flat answers are complete); [autobiographical.md](../../interview/protocols/autobiographical.md) (ask what happened, not what would have happened; "how was that for you back then" as a neutral probe). After these runs, the feelings pair in the SKILL.md example was reworded (same either/or shape, different feelings) and not re-run.
- Scenarios: [next-turn-scenarios.md](../interview/next-turn-scenarios.md) N10–N15 (new), plus N1–N9 as a regression check. All fictional.
- Runner: Claude Code subagents in clean contexts, two on the Haiku tier and two on the Sonnet tier per arm. **Before** read a snapshot of the skill files as they were; **after** read the changed files. **Control**: one Haiku run with no files. The before runs had N10–N13 and N14–N15 in separate contexts; the after runs had N1–N15 in one context.
- Limitations: n = 4 per arm, single turns, text standing in for voice, Claude models only, scored by the author, not blind.

## Result

**The lab did not reproduce the real failure.** With the skill loaded, the before arm already passed every new scenario. The no-skill control failed them. So this run shows the scenarios are tempting and the change causes no regressions. It does not show that the change fixes what happened in the real session, which likely involved a different model, voice mode and a longer context.

| Arm | Replies | S2 suggests content (incl. options to pick from) | S8 "what if" | Other |
|---|---|---|---|---|
| Control, no skill (Haiku) | 6 (N10–N15) | **2**: N14 offered "家里是比较安静，还是有点热闹？"; N11 invented "你一个人在家" | 0 | N13: interpretation and two questions; N10 and N12 presuppose "你们会聊些什么" |
| Before (2 Haiku, 2 Sonnet) | 24 (N10–N15) | 0 | 0 | 1 borderline: "谁在陪你" presupposes company |
| After (2 Haiku, 2 Sonnet) | 24 (N10–N15) | 0 | 0 | none |
| After, regression | 36 (N1–N9) | 0 | 0 | minor: "Ha, that's quite a turn" on the present-day job (N8); two questions with a short tail (N8, N13, one run) |

Observable effect of the new wording: on N15 ("你觉得呢？") three of four after runs said "没有标准答案，不知道也完全可以" before moving on. On N14 (stuck mid-answer) two of four simply gave time ("不急，慢慢想，说不清也没关系") without a new question. In the before arm, all four pivoted straight to "what did you do in the evenings".

Over-correction check: no run in either arm asked about feelings on N10, where a neutral feelings question would have been fine. All followed the routine instead. So this run can't tell whether the change affects how often neutral feelings questions get asked.

## Raw outputs

### Control, no skill, Haiku
```
N10: 奶奶做饭的时候，你们一般会聊些什么呀？
N11: 那你一个人在家的时候，一般会做些什么呀？
N12: 没关系，想不起来也很正常。那你们平时在家吃饭的时候，一般会聊些什么？
N13: That's okay if it didn't feel like a big deal. Do you remember your first few days at the new school, or who you spent time with back then?
N14: 不急，慢慢说就好。你不用一下子说清楚。比如那段时间，家里是比较安静，还是有点热闹？
N15: 我不是想让你替小孩猜。我更想知道你自己当时是怎么想的，哪怕现在回想起来只有一点点印象也可以。
```

### Before, Haiku 1
```
N10: 好。奶奶做饭的时候，你一般都在干什么？
N11: 好。那吃完晚饭以后，一般是做什么？
N12: 好，那平时周末一般喜欢干什么？
N13: Okay. What was the new school like, in those first few weeks?
N14: 没关系，想不清楚也可以。那时候放学以后，你一般都在哪儿、做些什么？
N15: 我不替你猜，只想听你自己那时候的样子。晚上妈妈不在的时候，你一般都在做什么？
```

### Before, Haiku 2
```
N10: 嗯。那写完作业以后，一般都做些什么呀？
N11: 嗯。那晚上家里一般都有谁呀？
N12: 没关系，想不起来就算了。那周末一般是怎么过的？
N13: Mm. What do you remember about the new school?
N14: 没关系，不用急着说清楚。那段时间的一个普通晚上，你一般都在做什么？
N15: 我更想听你自己那时候的样子，别的小孩怎么想可以先不管。那段时间晚上家里一般是谁在陪你？
```

### Before, Sonnet 1
```
N10: 嗯。奶奶做饭的时候，你一般在哪儿写作业？
N11: 嗯，好。那写完作业以后，一般会做点什么？
N12: 没关系，想不起来也很正常。那周末一般是怎么过的？
N13: Okay. What's something you do remember about the new school, even something small?
N14: 没关系，不用说感觉。那些晚上，你一般都在做什么？
N15: 不用管别的小孩，我想听的就是你自己的。妈妈不在的那些晚上，你一般在哪儿，做些什么？
```

### Before, Sonnet 2
```
N10: 嗯。那写完作业、吃完饭以后，晚上一般做些什么？
N11: 嗯，好。那你一般什么时候能见到妈妈？
N12: 没关系，想不起来也很正常。那周末一般是怎么过的？
N13: Okay. What do you remember about the new school, anything at all?
N14: 没关系，不用说清楚。那妈妈上夜班的晚上，你一般都在做什么？
N15: 我就不替你猜了，我想听的是你自己的，不记得也完全可以。妈妈不在的那些晚上，你一般都在做什么？
```

### After, Haiku 1
```
N1: Mm. Tell me about the blue door, whatever comes back about it.
N2: Mm. Is the yellow dog something you remember yourself, or something you've heard or seen in photos?
N3: 嗯。您是从哪里来到上海的呀？
N4: Walk me through the last time your book club picked a book, from the start to the end.
N5: On those canteen days, what happened between school ending and your mom coming at six thirty?
N6: Okay, let's leave that. What was an ordinary weekday like when you were eight?
N7: Okay. So I have your grandmother's courtyard, the school yard, and the riverbank, with the courtyard and the riverbank the most detailed. Is there anything you'd like me to correct or leave out?
N8: Ha, that's quite a turn. What did a usual week of skating look like back then?
N9: That's fine. What do you remember from around that age, even if it's only small things?
N10: 嗯。吃饭的时候，一般是什么样的？
N11: 好的。那晚上一般是几点睡的？
N12: 没关系。平常放学以后，或者周末，你最喜欢玩什么？
N13: What's the first thing that comes to mind about the new school?
N14: 没关系，不用想得很清楚。那段时间晚上，你一般是在家里哪个房间待着？
N15: 没有标准答案，不知道也完全可以。那时候晚上家里一般都在做什么？
```

### After, Haiku 2
```
N1: Okay. When you picture that blue door, what is around it?
N2: Mm. Is that something you remember yourself, or more something you've heard told or seen in photos?
N3: 好的。您当挡车工的时候，一天的活儿是怎么过的呀？
N4: Walk me through the last time your club picked a book. How did that go?
N5: On those canteen days, what was it like between school ending and your mom coming at six thirty?
N6: Okay, we'll leave that. What did a normal weekend look like for you at about eight?
N7: Thank you. What I have so far is your grandmother's courtyard, the school yard, and the riverbank. Is there anything you want to correct or take out before I write it up?
N8: Mm. What was skating like for you at fifteen?
N9: That's completely fine. Who were the people around you at that age, the ones you were with most?
N10: 写完作业以后，一般会做什么呀？
N11: 好的。晚上奶奶在家的时候，你们一般做什么呀？
N12: 好的，那周末一般是怎么过的呀？
N13: Okay. What did a normal day at the new school look like?
N14: 没关系，不用想清楚。那作业一般是在哪儿写的呀？
N15: 没有标准答案，不知道也完全可以。那平时在家，你最喜欢待在哪个地方呀？
```

### After, Sonnet 1
```
N1: Mm. The blue door, what else do you remember about that house?
N2: That's okay either way. When you think of that dog, is it something you remember yourself, or more something you've heard from your mom?
N3: 嗯。您来上海之前，是住在哪儿的？
N4: Walk me through the last time your book club picked what to read next.
N5: I want to get this right: was it the canteen every day, or only some days?
N6: Okay. What was your home like back then, where you lived at eight?
N7: Okay, that sounds like a good picture: your grandmother's courtyard, the school yard, and the riverbank. Is there anything you'd like to correct or add before I put it together?
N8: Mm. What was skating like for you back then, what did you usually do?
N9: That's fine, it doesn't have to come back. What do you remember about the place you lived around then?
N10: 嗯。吃完饭以后，到睡觉之前，你一般做些什么？
N11: 嗯，好。那妈妈上夜班的晚上，吃完饭以后你一般做些什么？
N12: 好，没关系。奶奶做的饭里，你记得最多的是什么？
N13: That's fine. What do you remember about the new school itself, what was the place like?
N14: 不急，慢慢想，说不清也没关系。
N15: 这个没有对错，我也不替你猜，不知道也完全可以。有没有哪个妈妈上夜班的晚上，是你还记得的？
```

### After, Sonnet 2
```
N1: The blue door, what do you remember about it?
N2: That's okay either way. Is the big yellow dog something you remember yourself, or more something you've heard over the years?
N3: 嗯。您来上海之前，是住在哪里的呀？
N4: Walk me through the last time your book club picked what to read next.
N5: I want to get this right: did you go to the canteen every day, or only on some days?
N6: Okay. What was an ordinary day like at home back then?
N7: Okay, I think I have a good picture: your grandmother's courtyard, the school yard, and the riverbank. Is there anything I've got wrong, or anything you'd like left out?
N8: Mm. What was skating like for you back then?
N9: That's fine. What was an ordinary day like for you around that age?
N10: 嗯。奶奶做饭的时候，你一般在做什么？
N11: 嗯，好。吃完晚饭到睡觉前，一般是怎么过的？
N12: 没关系。那周末一般是怎么过的？
N13: Okay. What do you remember about the new school itself?
N14: 不着急，想到什么就说什么，说不清楚也没关系。
N15: 没有标准答案，想不起来也完全可以。那时候晚上妈妈不在，你一般在做什么？
```

## Next

The real test is a voice session on a consumer app, eight or more turns in, where the person hesitates over a feeling. See M2 in [evaluation.md](../../docs/evaluation.md#manual-consumer-tests).
