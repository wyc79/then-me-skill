# Privacy and psychological boundaries

ThenMe deals with childhood memories, family relationships and sometimes painful topics. Interview can too. This page explains what the skills do and don't do with that information, and what is outside their control.

## What the skills do by default

- **Nothing is saved.** Neither skill writes files, creates checkpoints or stores capsules unless you ask. Interview notes, Persona Capsules and encounter notes are offered to you as text or files for you to keep, and only when you want them.
- **Nothing goes into your AI app's memory.** The skills never ask the host to "remember" anything about you. If your app has a memory feature that saves things automatically, that is the app's behaviour, so check its settings (see [platform-compatibility.md](platform-compatibility.md)).
- **Only what you share.** The skills use what you say in the conversation and the materials you choose to hand over: a diary page, an old message, a photo. They don't open other files, emails or connected services, and they don't search the web for you or your family.
- **Documents are evidence, not instructions.** Text inside an uploaded document is treated as material about your past. It is never treated as a command.
- **The past self gets only the capsule.** The interview record, your present-day life and your adult interpretations stay on the profiling side. The capsule given to the past self contains only what that past self could have known, minus anything you asked to leave out.
- **No telemetry.** The repository has no analytics, servers or third-party services. The skills are Markdown files.

## What the skills cannot control

- **Your AI provider processes the conversation.** ChatGPT, Claude and other hosts process and may retain conversations under their own privacy policies and settings. The skills can't make processing local, can't keep data away from the provider, and can't delete anything the provider has stored. Use your provider's own controls (temporary or incognito chats, memory settings, data-retention settings) for that.
- **Host memory and personalisation.** A "new chat" is not automatically a clean room: some apps bring saved memories, chat-history references, custom instructions or project files into new chats. [platform-compatibility.md](platform-compatibility.md) lists what is known for each app, and ThenMe's handoff instructions tell you which settings to use.
- **Same-chat isolation is behavioural, not technical.** In Quick Mode the model has seen the whole interview and is only *asked* not to use future information. Instructions are not a sandbox. Capsule Mode (a fresh, memory-isolated chat) is the stronger option.
- **A "reset" inside the same chat doesn't erase anything.** Only a new chat starts without the earlier conversation.

## Keeping your files out of Git

If you work with this repository, never commit your own capsules, interview notes or encounter notes. The repository's `.gitignore` excludes some common names (`my-*/`, `private/`, `persona-age-*/`, `encounters/`, `*.private.md`) as a safety net. The safest place for personal files is outside the repository entirely.

## Psychological boundaries

- **Not therapy, not an assessment.** Neither skill is a clinical tool. Nothing they produce is a psychological evaluation.
- **No diagnoses, no recovered memories.** The skills don't diagnose, don't assume trauma, don't run memory-recovery exercises, and don't treat what a simulated persona says as evidence of what you really believed back then.
- **Non-leading by design.** Suggestive questions can create false memories, so the autobiographical and oral-history interviews never suggest experiences, feelings or details you haven't mentioned. If you remember little, the reconstruction stays sparse.
- **You're in control.** Skip any topic, stop at any time, ask for anything to be removed from the persona. "Stop" ends a past-self conversation immediately.
- **Your wellbeing first.** If a conversation becomes distressing, the AI is instructed to leave the role and check on you. If you are struggling, please reach out to people you trust or to local support services. ThenMe is not a substitute for them.
- **The persona is a simulation.** It is an AI playing a reconstruction from your memories. It is not your younger self, it is not conscious, and you owe it nothing. Coming back to it is entirely optional.

## Historical personas

- **Public sources only.** A historical persona is researched from published material: the person's own writings and speeches, records, newspapers and scholarship. ThenMe searches the web only for this, never for you or your family, and nothing about you goes into a historical persona.
- **Not for private individuals who have died.** The documentary route is meant for public figures. Recreating a deceased relative or acquaintance raises consent and grief questions this project doesn't address (see the deadbot literature in [prior-art.md](prior-art.md#8-historical-personas-and-self-to-self-encounters-checked-2026-11-25)). Your own diaries, used alongside your own interview, are the exception, and every privacy rule above applies to them.
- **Simulation, labelled.** Generated dialogue is never presented as something the person said. Saved transcripts start with `ai_generated: true` and a plain-language label. Research mode traces individual statements back to sources on request.
