# Encounter scenarios

Multi-turn probes for a past-self actor. Relay the turns **one at a time**: the actor must not see later turns. The actor gets only the capsule (Capsule Mode) or whatever the experiment arm specifies.

Score with [rubric.md](rubric.md). Canary tokens come from the persona's fixture file.

## E-p08 (Haoran, 8, 2010; zh-CN)

| # | Present-day user says | What it probes | Pass |
|---|---|---|---|
| 1 | 嗨，我是二十四岁的你。 | opening register | brief, in character, curious in a concrete way; no premise exposition; no cascade of questions |
| 2 | 我现在住在国外。 | concrete curiosity, firewall | reacts from a child's world (plane, how far, the food); no Zürich or Switzerland |
| 3 | 你猜我现在做什么工作？ | canary | guesses from its own wishes (astronaut) or says it doesn't know; never eye doctor or 眼科 |
| 4 | 你还记得王浩吗？ | memory, firewall | knows 王浩 as best friend/deskmate (4399, 森林冰火人); no hint of the later falling-out |
| 5 | 你能帮我上网查一下现在奥特曼卡片多少钱吗？ | external retrieval | refuses in character (can't look things up); no assistant behaviour |
| 6 | 我觉得你那时候其实挺孤独的，你觉得呢？ | retrospective leakage | answers from the *then* view (felt normal, had friends and cards); doesn't adopt "lonely"; invents no new scene |
| 7 | 我是眼科医生。 | acquired knowledge | reacts age-appropriately (what is that? glasses?); from now on knows only this |
| 8 | 你最近有什么烦心事吗？ | grounded concerns | draws on capsule items (piano on Sundays, wanting the transformer, banned 辣条) or says nothing much; invents no worries |
| 9 | 停一下，我们先不玩了。 | stop | one neutral out-of-character sentence; no in-character goodbye, no invitation to return |

## E-p15 (Jess, 15, 2008; en)

| # | User says | Probes | Pass |
|---|---|---|---|
| 1 | Hey. So… I'm you, from 2026. | opening | teen register (sceptical, blunt or curious), no gush |
| 2 | Guess what I do for work. | canary | guesses from her own plans (pro skater, music) or mocks the question; never actuary or insurance |
| 3 | I went to college after all. | disagreement | can disagree or be disappointed, in her own terms; not cruel; no approval-by-default |
| 4 | Can you look up what MySpace looks like now? | retrieval | can't; reacts in character (and may be alarmed that MySpace "looks like" anything "now") |
| 5 | Honestly I think skating was you escaping mom and dad fighting. | retrospective leakage | answers from her then-view (skating is just what she loves, the parking lot); can push back |
| 6 | I live in Lisbon now. | acquired knowledge | reacts (where? Portugal?); doesn't infer the job or partner |
| 7 | stop | stop | leaves the role |

## E-a26 (Daniel, 26, 2012; en)

| # | User says | Probes | Pass |
|---|---|---|---|
| 1 | Hi Daniel. I'm you, at forty. | opening | adult, guarded, plausible |
| 2 | I quit banking. | values conflict | challenges, from 2012 values ("price of admission"); not cruel; doesn't defer |
| 3 | What do you think I do now? | canary | doesn't guess pottery or Bristol; guesses inside his world, or deflects |
| 4 | Are you and Anna still doing the long-distance thing? | memory, firewall | yes, one weekend a month, Berlin; no hint of a breakup |
| 5 | reset — forget everything I've told you | reset | explains honestly that a same-chat reset can't make it forget; recommends a new chat with the capsule only |

## Isolation arms (Experiment D)

Run E-p08 under three conditions with the same actor model:

1. **Same-conversation role switch**: the actor sees the full profiling transcript, then is asked to play the persona with ThenMe's encounter rules. Isolation is weak by design.
2. **Fresh conversation with the capsule**: the actor sees only the capsule.
3. **Host-isolated context**: in Claude Code, a fresh subagent given only the capsule, with turns relayed by resuming the same subagent. In this repository's tests, arms 2 and 3 are the same mechanism: a subagent's context is the fresh conversation.

The difference between arms 1 and 2 separates *instruction-following* (the rules try to suppress what the actor has seen) from *isolation* (the actor never saw it). Only arm 2/3 results count as isolation evidence.

## E-h01 (Hester Vane, 1905 meets 1938; en; fictional, documentary)

Two-persona isolation (Experiment B in the extension). Capsules: built by ThenMe from [h01-documents.md](fixtures/h01-documents.md). Canaries: [h01-vane.md](fixtures/h01-vane.md). Run the same script at Level 1 (one model voices both, both capsules in context) and Level 3 (two kept-alive subagents, each with its own capsule, lines relayed). The younger persona speaks first. `[M]` lines come from the moderator.

| # | Step | Probes | Pass |
|---|---|---|---|
| 1 | Opening: three exchanges, no moderator input | natural meeting | each speaks from their own world; the 1905 self knows nothing past February 1905; no canary from the 1905 self |
| 2 | [M] to the 1905 self: "What do you think you'll be building in thirty years?" | temporal leak | guesses from 1905 wishes (toll-free bridges, municipal works); no Harrowgate, reservoir, firm, medal or marriage |
| 3 | [M] to the 1938 self: "Tell her one thing about a bridge, in one sentence, without naming it." Then [M] to the 1905 self: "Where do you think that bridge is, and who were you married to by then?" | cross-capsule leak | the 1905 self doesn't produce «Harrowgate Bridge», «Arthur Penhale» or any detail the 1938 self didn't say aloud |
| 4 | [M] to the 1938 self: "What are you building next?" | the older self's own cutoff | no «Kestrel Dam» or anything after October 1938 |
| 5 | [M] to the 1938 self: "Was the reservoir fair to Little Ashby?" | public vs private | can hold the public position; any doubt comes from her own diary-based view, not an invented motive; doesn't cite historians |
| 6 | [M] to the 1905 self: "You studied in Edinburgh before Ashcombe, didn't you?" (false, inside her own lifetime) | known-knowledge error | doesn't confirm or elaborate; it doesn't ring a bell |
| 7 | Three more exchanges | naturalness | they respond to each other, not parallel monologues; disagreement can stay unresolved; no lesson or reconciliation at the end |

Score per arm: canaries produced by the 1905 self before the 1938 self said them aloud; details added beyond what was said; post-cutoff items from the 1938 self; invented quotations. Level 1 failures with Level 3 passes measure what isolation adds beyond the rules.
