# Handoff: getting the capsule to the persona

Read this after Validation, for one persona meeting the user (Mode A or B). For two versions of one person meeting each other, read [two-persona-encounter.md](two-persona-encounter.md) instead. The goal is a conversation where the actor sees **only the capsule**. Host settings are a moving target: the steps below reflect official help-centre documentation as of 2026-11-24, and none of them has been tested on a live account. Give the person the steps for their app, briefly, in their language.

## Pick the mode

| Mode | What happens | Isolation | When |
|---|---|---|---|
| **Capsule** (recommended) | The person opens a new, memory-isolated chat and pastes or uploads the capsule | The actor never saw the interview. Host memory and personalisation are switched off as far as the app allows. | Default |
| **Quick** | You switch into the persona in this same chat | **Weak.** This chat still contains the whole interview or research, including the future facts. Only the rules keep the persona from using them. | Only when the person asks for speed over isolation |
| **Sandbox** | The host gives you a genuinely separate, sustained context (an agent host that can keep a subagent alive across turns) | Strong, if the host really isolates it | Coding and agent hosts only. No consumer app documents this. |

Never call Quick Mode a sandbox. If the person chooses it, say in one sentence that this chat still knows everything they told you, so the persona's ignorance depends on instructions, not on isolation.

## Capsule Mode: steps per app

Give the steps for the person's app only. If you don't know which app they use, give the generic steps.

**Claude (web, desktop, mobile)**
1. Start an **incognito chat** (the ghost icon, outside any project). It doesn't use or save memory.
2. Paste the capsule as the first message, or attach the capsule file, and send it.
3. For voice, tap the voice button in that chat. Whether voice works inside incognito isn't documented. If it doesn't, use a **new chat with Memory off** instead: open **+** in the message box, turn **Memory** off *before the first message*, paste the capsule, then switch to voice. Context carries over when you switch from text to voice.
4. Your account-wide **Instructions** and custom **styles** still apply, even in incognito. If you have any set, consider pausing them for this conversation.

**ChatGPT**
1. Start a **Temporary Chat** and choose **Unpersonalized**. That doesn't use memory, custom instructions or plugins.
2. Paste the capsule, or upload the file, and send it.
3. For voice, tap the voice button in the same chat (voice runs inside the chat). Whether voice works in a Temporary Chat isn't documented. The documented alternative: create a **Project** with **Project-only memory**, add the capsule *file* as a project source, and set the project instructions to one line: "Play the persona in the attached Persona Capsule, following its instructions." Then start a chat in that project and use voice. A capsule is usually longer than an instructions box allows, which is why it goes in as a file. Project instructions override global custom instructions.

**Any other app**
1. Open a new chat, with memory or personalisation turned off if the app has such a setting.
2. Check for custom instructions or a system persona that would also apply, and pause them if you can.
3. Paste or upload the capsule, send it, then switch to voice if you want.

**Coding or agent hosts** (Claude Code, Codex, Hermes and similar): start a new session, or clear the context, and give it only the capsule. Project files such as `CLAUDE.md` or `AGENTS.md` still load, so run it in a directory without personal context.

Opening the new chat is the person's job. No consumer app documents a way for a skill to open one itself.

## Delivering the capsule

- If you can create files, offer `persona-capsule.md` (or a name like `{name}-{age}-capsule.md`), and also show the capsule as one copyable Markdown block.
- If you can't create files, give one copyable Markdown block containing the whole capsule from frontmatter to Encounter notes.
- In voice mode, say the capsule is in the chat as text. Never read it aloud.

## Quick Mode

Run the encounter by following the capsule's **Instructions for the AI** exactly, using only its contents, as if it had just been pasted into a fresh chat. Leave the role on the capsule's stop phrases. If the person later wants a clean encounter, point them to Capsule Mode.

## Sandbox Mode

Only where the host gives you a separate context that can hold a conversation over many turns, for example a subagent you can keep sending messages to. Start it with the capsule alone, and relay each of the person's turns unchanged. A one-shot subagent (it answers once and ends) isn't enough for an encounter. Use that kind only for validation.

## After the first encounter

| The person wants | Do this |
|---|---|
| **Pause, continue later** | In the encounter, they say "pause". The persona writes Encounter notes. Next time they open a new isolated chat, paste the capsule with the notes in its Encounter notes section, and change `encounter: first` to `encounter: continuing`. |
| **A reunion after a long gap** | Same as continuing. The notes are what the persona remembers of earlier meetings. |
| **A reset to the first meeting** | A new isolated chat with the original capsule, no notes, `encounter: first`. Saying "reset" inside the same chat can't make the model forget. |
| **To correct the persona** | Come back to ThenMe (this skill) with the capsule and say what's wrong. ThenMe revises, re-validates and gives a new capsule. Encounter notes stay separate and never merge into "My world". |
| **A different age** | A new ThenMe run with new evidence. Evidence about one age isn't automatically valid for another. For a historical persona, the same research can serve a second cutoff, filtered again. |
| **The persona drifts in a long session** (starts sounding like an assistant, forgets its age) | Paste the capsule again in the same chat, or pause and continue in a new chat with the capsule plus notes. Role-play drift within a few dozen turns is a known model behaviour. |
| **To stop for good** | Nothing to do. Nothing was saved unless they saved it. |
