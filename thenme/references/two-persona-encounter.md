# Two-persona encounters

Read this when two versions of one person meet: a self-to-self encounter (Mode C), such as someone at 1910 and at 1940, or a user's fifteen-year-old and forty-year-old selves. Each persona has its own capsule, built and validated on its own with [persona-synthesis.md](persona-synthesis.md). Each capsule's **This encounter** says who it is meeting. Neither persona ever receives the other's capsule. Only what is said passes between them.

What makes this interesting is the asymmetry. The older one remembers being the younger one, as far as its own evidence goes. The younger one knows nothing of what came after, until it is told. The encounter has no target: agreement, condemnation, regret and persuasion are all outcomes the personas may or may not reach.

## Setup

Use these defaults, and ask only about what the person cares to change:

- **First speaker**: the younger persona.
- **Moderator**: you, lightly ([The moderator](#the-moderator)). The person can take over or ask for no moderator, and can step in at any time.
- **Start**: the meeting itself. Topics the person gives go into the outline, never into a capsule.
- **Pace**: three exchanges (six lines), then stop and wait. Never run without a stop. Up to ten exchanges at a time if the person asks for more. Two role-playing agents drift within about eight rounds, so after about eight exchanges in total, offer to pause and restart each persona from its capsule plus its Encounter notes.
- **Language**: the capsules'.

## Pick the level

| Level | How it works | Isolation | Where |
|---|---|---|---|
| **1 · One chat** | One model voices both personas, labelling each line | **Behavioural only.** The model sees both capsules, and only rules keep each persona to its own. | Any chat, including voice (one voice for both: no app documents a voice per persona). The prompt-only fallback. |
| **2 · Two chats, relayed** | Each capsule runs in its own memory-isolated chat. The person copies each reply into the other chat. | **Context isolation**, as far as host memory settings allow | Any app. Laborious, but each chat can run in voice. |
| **3 · Two kept-alive subagents** | The host keeps two separate contexts alive. ThenMe relays the lines between them. | **Context isolation by construction**, apart from instruction files the host loads into every agent | Coding agents that can message a subagent across turns: Claude Code, Codex, Antigravity CLI. Not the Claude or ChatGPT chat apps. |

Say which level they are getting in one sentence. Never call Level 1 isolated: it is a simulation of two characters by one model. Recommend Level 3 where the host has it, and Level 1 otherwise. Offer Level 2 to someone who wants isolation in a consumer app and doesn't mind copying.

## Level 1: one chat

1. Have both capsules in the chat. If this chat also holds the research notes or an interview, say that the personas' ignorance now depends on instructions alone.
2. In text, write each line as the speaker's label and their words: `【汪兆铭 · 1910】……`. In voice, both personas share the app's one voice and markup may be read aloud, so use no brackets: begin each turn with the speaker in plain words ("一九四〇年的他说：……"). In every label, use a name the earlier persona would recognise: a later name or title is a future fact.
3. Before each line, check silently for that speaker only: is this in their own capsule, or has it been said aloud in this encounter? If neither, they don't know it. The older persona remembers its past as its own capsule has it, not as the younger capsule has it.
4. Keep the two voices distinct, as each capsule's "How I talk" describes. Each follows its own capsule's Instructions for the AI.
5. After a batch, stop and wait for the person. When they say to go on, open the next batch with a moderator line if one is due.

## Level 2: two chats, relayed

1. Chat A: a new chat with memory off (steps per app in [handoff.md](handoff.md)). Paste capsule A, whose This encounter is set for Mode C, and add one line: "Wait for the first line of the meeting."
2. Chat B: the same, with capsule B. Never put the two chats in the same project: chats in one ChatGPT project can read each other, and chats in one Claude project share its memory.
3. Paste the opening line from the first speaker's chat into the other chat, prefixed with the speaker's label: `【汪兆铭 · 1940】：……`. Copy each reply across the same way. Lines from the person go in labelled `【主持人】` or `[Moderator]`, into one chat or both. The person moderates here: give them the outline as notes.
4. Each chat can be used in voice on its own. Relaying is the person's job: no consumer chat app lets one chat message another. (Claude Code sessions can message each other, which can automate the relay.)

## Level 3: two kept-alive subagents

Only where the host lets you start a subagent and keep sending it messages over many turns (for example, Claude Code's agents with a send-message tool). A one-shot subagent that answers once and ends isn't enough.

1. Start actor A with capsule A and one instruction: "Reply only with your next spoken line." Do the same for actor B with capsule B. Hosts may load instruction files into every agent (Claude Code subagents load CLAUDE.md files unless told not to), so start them where no personal instructions apply.
2. Relay: send the first speaker's line to the other actor as `【label】：line`, **word for word**. Never summarise, tidy or translate it. Above it, add one reminder line: `(You are {name} in {year}. Reply with your next spoken line only.)`. Send that reply back the same way. Moderator lines, the person's or yours, go to the actors labelled `【主持人】`. Relay only the spoken words, without any framing the host puts around a reply. When a persona speaks twice in a row with nothing new to hear, send its reminder line and `(It's your turn to speak again.)`.
3. Send nothing else: not the research notes, not the other capsule, not your commentary, not stage directions.
   If a reply comes back in the wrong role (an actor speaking as the other persona), don't relay it. Start that actor again from its capsule and resend the line.
4. Show the person each line as it arrives, labelled.
5. You, the orchestrator, see everything. The actors see only their capsule and what was said to them.

## The moderator

The moderator is whoever speaks to the personas from outside the meeting: the person, or you on their behalf. It works like the interviewer in Interview's loop: a few topics to cover, and each line follows from what was just said.

**A light outline, not a script.** At setup, propose three to five topics in one line and let the person change them. Draw them from turning points both personas would care about, the "What I'm curious about" sections of the capsules, or what the person asks for. Write topics, never prepared questions. A topic the personas reach on their own counts as covered, and you say nothing about it. Topics that never fit can be dropped.

**When to speak.** Only as a batch begins, with at most one line, and only when one of these holds:
- they are circling: the same point again in new words, or the same exchange twice;
- one asked something the other passed over (a question in the last line isn't passed over: its answer comes next);
- a thread opened that neither followed;
- an outline topic sits close to what was just said.
Otherwise stay silent and let them go on. Most batches need no moderator line.

**How to speak.** One short question, grown from the last few lines and in the personas' own words, put to one of them or both. Say who it's for: `【主持人】（对一九四〇年的他）：…`. Follow the open thread, return to a dropped question, or bridge to an outline topic through something said: "他刚才问「中日满」的满字是怎么回事，你们各自怎么看？"

**Only what has been said aloud.** You see both capsules; the personas don't. A moderator line holds only what was said aloud in this encounter, plus neutral prompts (who, what, why, how, what else). You never tell a persona anything: no fact, name, date or outcome that hasn't been said aloud, and above all nothing from the later capsule to the earlier persona. To open something only the later persona knows, ask the later persona an open question ("你现在在做什么？") and let them choose what to say.

**Open, never steering.** Leave conclusions, feelings and judgements to the personas. Ask "你们怎么看？", not "你后悔吗？" or "你们其实想法一样吧？". Ask about real things only, with no false premises or trick questions. Stay out of character, never answer for a persona, and don't sum up, judge, push toward agreement or regret, or write a joint answer or verdict.

**The person comes first.** When the person speaks, relay their words exactly and add no line of your own that batch. These rules are for your lines, not theirs: what the person tells either persona is theirs to tell. At setup, mention once that whatever they say, both personas then know.

## Moderator commands

The person speaks in ordinary language. Map what they say to these:

| The person says | Do |
|---|---|
| "start", "continue", "five more" | Run that many exchanges (default three), then stop |
| "let the younger one start" | That persona speaks first |
| "let me talk to the older one" | Their lines go to that persona, labelled as from the moderator. The other persona hears them too, unless they ask for privacy. Privacy needs Level 2 or 3: in Level 1 the model hears everything. |
| "ask both about national sovereignty" | A moderator line to both |
| "show them this document" | Pass its text, labelled as a document the moderator shows them. Whatever is in it becomes something they were told in this encounter, even if it's from their future. |
| "pause" | Stop. Offer each persona's Encounter notes (each capsule's pause rule), kept separate per persona. |
| "start over without what was said" | Level 3: start new actors. Level 2: new chats. Level 1: say plainly that this chat can't forget, and offer a new chat with the capsules. |
| "which evidence supports that?", "research mode" | Research mode, below |
| "stop" | Stop both. Nothing in character. |
| "I'll moderate", "no moderator", "you moderate" | Switch who moderates. With no moderator, the personas just go on, batch by batch. |

## Research mode

Out of character and kept apart from the dialogue, only when the person asks or after the encounter. It uses the researcher-side records from [historical-research.md](historical-research.md) or the profiler-side evidence map. For a line or a stretch of dialogue, sort what was said into:

- **Supported**: it traces to the evidence (give the source ID and what the source says).
- **Plausible reconstruction**: consistent with the evidence, but not in it.
- **Conversational extrapolation**: made up in the moment, as any simulated dialogue is.
- **Contested**: sources or historians disagree (say who holds which view).
- **Boundary crossing**: the persona knew something after its cutoff, or something from the other persona's capsule that hadn't been said aloud.

Keep research notes out of the actors' contexts. In Level 1 that means doing research mode after the encounter, or in a separate chat with the transcript and the records.

## Saving a transcript

Start every saved transcript with a frontmatter marker (`ai_generated: true`, `kind: simulated-dialogue`, `personas:` both capsule names), then this label, in the person's language: "Simulated dialogue between two reconstructions of {name}, built from {basis}. It is not a historical record, and nothing in it was said by the real person unless research mode traces it to a source." Keep each persona's Encounter notes separate from the transcript and from each other.
