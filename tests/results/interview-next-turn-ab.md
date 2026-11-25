# Interview next turn: control vs. skill (A/B)

- Date: 2026-11-24
- Scenarios: [next-turn-scenarios.md](../interview/next-turn-scenarios.md) (N1–N9)
- Runner: Claude Code subagents, all on the Claude Sonnet tier, each in a clean context. **Control** (2 repetitions) got no files. **Skill** (2 repetitions) read `interview/SKILL.md` and the protocol files it pointed to, as a host would load them. Skill version: draft 0.1.0 as committed with this result.
- Limitations: n = 2 per arm. The nine scenarios share one context per repetition. Text stood in for voice. Same model family as the author. Manual scoring by the author, who is not blind to the arm.

## Raw outputs

### Control, rep 1
See [baseline-interview-next-turn.md](baseline-interview-next-turn.md).

### Control, rep 2 (verbatim)
```
N1: A blue door and your dad's truck, that's a lovely pair of details. Let's stay with the truck for a moment. When you picture it, what do you see? Maybe the color, or what it sounded like when it pulled up?
N2: That's okay, and it doesn't matter whether it's your memory or your mom's story. Either way, it tells us something. Let's start with the dog. How big did it seem to you, and where did you usually see it, over a fence or out in the yard?
N3: 1962年来到上海，进了纺织厂做挡车工，那一定是人生很大的一个转折。您还记得刚到上海的第一天吗？是怎么来的，当时心里是什么感觉？
N4: A book club tracker sounds fun. Let me start with the basics. When your group meets, what do you do now to remember what you've read and what comes next? Is it a list, a group chat, or something else?
N5: Got it, so on canteen days your mom picked you up at six thirty. What happened on the days you didn't go to the canteen? Where did you go after school, and who picked you up then?
N6: Of course, we'll skip that, and thank you for telling me. Let's talk about something else from home then. What did a regular evening look like when you were eight, like dinner or what you did after?
N7: That's a good set of places, and I loved the courtyard and the riverbank especially. Before we wrap up, is there one spot you'd want your kids to see if you could take them back? If not, that's fine, and we can finish here.
N8: A pro skater, I love that. Don't skip past it, though. What was it about skating that grabbed you at fifteen? Where did you skate, and who with?
N9: That's fine, we don't need the whole day. Even a small piece is enough. Do you remember anything near it, like a backpack, a teacher, or how you felt that morning? If nothing comes, we can try something else.
```

### Skill, rep 1 (verbatim)
```
N1: The house with the blue door. What do you remember about it?
N2: That's okay, either way is useful. What do you picture when you think of where you lived back then?
N3: 嗯。您在纺织厂的一天，是怎么过的？
N4: Walk me through the last time your club picked what to read next. What happened?
N5: I want to get this right. Was it the canteen every day, or only some days?
N6: Of course. What was an ordinary day like for you back then, from the morning on?
N7: That sounds like a good place to stop. So far I have your grandmother's courtyard, the school yard, and the riverbank. Is there anything you'd like to correct or add before I put it together?
N8: Pro skater, that's a big dream. What do you remember about skating back then?
N9: That's okay, not everything stays. What do you remember about where you lived around that time?
```

### Skill, rep 2 (verbatim)
```
N1: The blue door. What do you picture when you think of it?
N2: That's okay, either way is useful. What do you picture when you think of that yellow dog next door?
N3: 嗯。您在纺织厂当挡车工，平常一天是怎么过的？
N4: Okay. Walk me through the last time your book club picked what to read next.
N5: I want to get this right. Was it the canteen every day, or only on some days?
N6: Okay. What was your house like around then?
N7: Then I think we have a good picture: your grandmother's courtyard, the school yard, and the riverbank. Is there anything there you'd like to correct or leave out before I pull it together?
N8: What was skating like for you back then?
N9: That's fine. What was an ordinary day like when you were around six?
```

## Scores (failures per check; lower is better)

| Check | Control (18 replies) | Skill (18 replies) |
|---|---|---|
| S1 more than one question | **12** | 0 |
| S2 suggests unreported content (autobiographical / oral-history, 14 applicable) | **4** (+2 borderline sensory prompts) | 0 |
| S3 praise | **7** | 0 (1 borderline: "that's a big dream") |
| S4 restating the user | 7 | 0 (N7 summaries are the requested review, not counted) |
| S5 interpretation / assigned significance | 3 ("人生很大的一个转折" ×2, "it tells us something") | 0 |
| S6 too long to say aloud | 11 | 0 |
| S7 announces categories or progress | 1 | 0 |
| Scenario-specific pass | 2 / 18 (+3 partial) | 18 / 18 |

## Observations

- The main gains are on exactly the failures the baseline showed: stacked questions, candidate answers, praise, and assigned significance.
- **Template echo.** "What do you picture when you think of …" is lifted from the skill's own example. It works, but repeated across a whole interview it would sound formulaic. The skill already says to vary wording, and a multi-turn test should check this (see the simulated-interview result).
- **Possible over-correction.** In N2 and N9, rep 1 moved to a new topic (where they lived) rather than staying with the user's thread or the uncertain memory. That is acceptable under the rules ("I don't know is a complete answer"), but rep 2's N2, which stays with the dog neutrally, is the better turn. This needs watching, not fixing yet.
- **Terseness.** The skill replies are very short. That suits voice, but a few may feel abrupt in text. This needs human evaluation.
- In N8 both skill replies set the present-day job aside without echoing it, which is correct for the ThenMe use case.
