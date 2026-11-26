# Architecture

Two skills share one repository: **Interview**, a domain-independent adaptive interviewer, and **ThenMe**, which reconstructs a person at a point in time and lets that persona meet someone. ThenMe's evidence comes from an interview (through Interview), from documents, or both. The persona meets the user (their own past self, or a historical figure) or another version of itself. Everything is Markdown read by the host model. There is no runtime, server, API key or database.

## Repository layout

```text
then-me-skill/
├── interview/                  the Interview skill (canonical source)
│   ├── SKILL.md                loop, question rules, evidence kinds, completion, voice, privacy
│   ├── protocols/              generic · autobiographical · oral-history · requirements
│   ├── references/             evidence.md (note format, outputs) · voice.md (host voice setup)
│   └── templates/              protocol.md (the protocol interface) · checkpoint.md
├── thenme/                     the ThenMe skill (canonical source)
│   ├── SKILL.md                stages, Interview lookup, rules
│   ├── references/             profiling-protocol · age-adaptation · historical-research ·
│   │                           persona-synthesis · handoff · two-persona-encounter
│   └── templates/              persona-capsule.md (also the single source of the actor rules)
├── docs/  examples/  tests/  scripts/
└── (dist/ is generated, never committed)
```

Folders that are *not* there, and why:
- **No `schemas/`.** The canonical capsule is Markdown, and `scripts/validate.py` checks its structure directly. A JSON schema would mean a second representation with no consumer, so it is deferred until something needs JSON.
- **No root `SKILL.md` and no `skills/` folder.** A root `SKILL.md` stops `npx skills` discovery (it stops at the first `SKILL.md`). Root-level skill folders are discovered, which was verified with `npx skills add --list`.

## Dependency boundary

```text
ThenMe ──uses──▶ Interview          Interview ──knows nothing about──▶ ThenMe
```

| Interview owns | ThenMe owns |
|---|---|
| The per-turn loop (take in → note → update coverage → choose move → ask one question) | Who and when (one persona or two); reconstruction caveat |
| Question rules and the three question policies (`non-leading`, `open`, `proposals`) | The profiling protocol: *what* to find out about a past self. Documentary research, which doesn't use Interview at all. |
| Evidence kinds and notes, contradiction handling, uncertainty | ThenMe evidence tags (`era`, `knew_then`, `seed`, `exclude`) |
| Coverage, sufficiency, user-directed completion, checkpoint | Temporal classification and filtering; persona synthesis |
| Voice-friendly interviewing | Persona Capsule (one format for every persona); validation; handoff, isolation modes and two-persona levels |
| Generic outputs | Encounter rules, curiosity, encounter memory, reset and resume |

The interface between them is a **protocol**: a Markdown file in the shape of `interview/templates/protocol.md`. ThenMe's `references/profiling-protocol.md` is one. It `extends: autobiographical`, adds ThenMe's topics and evidence tags, and asks for its own output format. Interview runs it like any other protocol. `scripts/validate.py` fails the build if any file in `interview/` mentions ThenMe.

## Distribution and composition

The Agent Skills spec has no way to declare a dependency between skills. The Claude consumer app documents that "skills can't explicitly reference other skills", and no installer resolves dependencies (see [platform-compatibility.md](platform-compatibility.md)). So:

| Path | How Interview reaches ThenMe | Where it works |
|---|---|---|
| **1. Interview alone** | n/a | Everywhere: `interview.zip`, `npx skills add … --skill interview`, `interview-portable.md` |
| **2. Composed**: ThenMe plus a separately installed Interview | ThenMe's SKILL.md loads the installed `interview` skill | Coding agents that install both folders from the repo (`npx skills add … --skill '*'`). Verified that both install side by side. |
| **3. Standalone**: ThenMe with Interview bundled | `scripts/package.py` copies `interview/` into `thenme/references/interview/` at build time, renaming `SKILL.md` to `INTERVIEW.md` and stripping its frontmatter so it can't be discovered as a second skill | Consumer apps (`thenme.zip`) and chats without skill support (`thenme-portable.md`) |

ThenMe's SKILL.md looks for Interview in this order: bundled copy, then installed skill, then a clear message to the user. It never improvises its own interview method. The bundled copy is **generated, never edited or committed**. Unit tests check that the bundled file contains the canonical text byte for byte and that the source `thenme/` holds no copy.

**Release artifacts** (`python3 scripts/package.py` → `dist/`):

| Artifact | Contents | For |
|---|---|---|
| `interview.zip` | `interview/` | Uploading to Claude (Customize › Skills) or other hosts |
| `thenme.zip` | `thenme/` + bundled Interview | Same. One upload gives the complete ThenMe. |
| `interview-portable.md` | Interview as one Markdown file | Attaching to any chat or ChatGPT Project when skills aren't available |
| `thenme-portable.md` | ThenMe plus bundled Interview as one file | Same |

Each ZIP has exactly one top-level folder, named like the skill, as the Claude upload requires. Archives are deterministic, and tests, docs, examples and scripts are excluded.

## Data flow and the temporal firewall

Three evidence routes, one capsule format:

```text
 interview (Interview + profiling protocol) ─┐
 documents (historical-research.md) ──────────┼─▶ evidence notes, same line format and tags
 both (a user's diaries plus an interview) ───┘          │
                                                          ▼  persona-synthesis.md, once per cutoff
                                              Persona Capsule v2 (one per persona)
                                              actor rules + This encounter + My world
```

The firewall checks four things per item: when it happened, when the persona knew it, when the account was written, and whether it carries hindsight. For an interview, hindsight is today's telling (`view=now`). For documents, it's any later account: a memoir, a biography, a historian. Two personas of one person share the research and are filtered separately. The later one has its whole life up to its cutoff, with recent years in detail and distant ones as a summary line. The earlier one never sees the later one's evidence or capsule.

The personal route in detail:


```text
 Session A: profiler (ThenMe + Interview), ideally voice for the interview, text for synthesis
   interview turns ──▶ evidence notes (kind + source/clarity/when/view + era/knew_then/seed/exclude)
                          │
                          ▼  persona-synthesis.md: classify each item by three moments
                          │  (when it happened · when the past self knew it · when today's view formed)
            ┌─────────────┴──────────────┐
            ▼                            ▼
   Persona Capsule (Markdown)      profiler-side only: evidence map, future-facts list,
   actor rules + "My world"        validation findings (kept only if the user asks)
            │
            │  user copies it (Capsule Mode) into a memory-isolated new chat
            ▼
 Session B: actor (any host, skill not required) ◀──▶ present-day user, by voice or text
            │
            └── "pause" ──▶ Encounter notes (acquired knowledge, kept apart from "My world")
```

**Isolation levels, in increasing strength:**
1. **Behavioural**: the actor rules say what not to know. These rules are in every capsule and are the only protection in Quick Mode. They are instructions, not a sandbox.
2. **Context isolation**: the actor's conversation never contains the interview (Capsule Mode, or a host subagent). This is what actually keeps future facts away from the model.
3. **Memory isolation**: host settings stop global memory and personalisation from leaking in (Incognito or Memory off on Claude, Temporary Chat (Unpersonalized) or project-only memory on ChatGPT). Account-wide instructions and styles can still apply on some hosts.
4. **Tool isolation**: the actor rules forbid lookups. Hosts may still expose tools, and a skill can't remove host tools.

Code-execution sandboxing is irrelevant to all of these: a sandbox doesn't isolate what the model has read.

## Encounter modes and isolation

| Mode | Who meets whom | Mechanism |
|---|---|---|
| **A · Personal** | the user and their past self | One capsule, Capsule Mode (handoff.md) |
| **B · Historical** | the user and a historical persona | One capsule, the same Capsule Mode. Only its This encounter section differs. |
| **C · Self-to-self** | two versions of one person, the user observing or joining | Two capsules, at one of three levels (two-persona-encounter.md): **1** one model voices both (behavioural isolation only); **2** two chats relayed by the user (context isolation, subject to host memory); **3** two kept-alive subagents relayed word for word (context isolation by construction, in coding agents only) |

Research mode is out of character and runs on the researcher-side records. It sorts statements into supported, plausible reconstruction, extrapolation, contested and boundary crossing. Those records never reach an actor.

## Three memory layers

| Layer | Where it lives | Changes when |
|---|---|---|
| **Original memory** | Capsule "My world" | Only when the user corrects the reconstruction (back in ThenMe) |
| **Acquired knowledge** | Encounter notes, written on "pause" | Each encounter. Never merged into "My world". |
| **Working state** | The live encounter chat | Every turn. Gone when the chat ends. |

A reset is the original capsule in a new chat. A reunion is the capsule plus encounter notes in a new chat.

## Heavy preparation, lightweight interaction

| Done by a capable text model, rarely | Done by the native voice or chat model, every turn |
|---|---|
| Evidence classification, synthesis, seed transformation, capsule writing, validation | Interview questions and follow-ups (Interview's loop) |
| Clean-context audit (where the host has subagents) | Persona replies, curiosity and reactions (capsule rules) |

Neither per-turn loop needs scripts, JSON state or a second model call. Each user message is one iteration of the loop, inside one model turn.

## Single sources of truth

| Mechanism | Canonical file |
|---|---|
| How to interview | `interview/SKILL.md` |
| What a protocol is | `interview/templates/protocol.md` |
| What to ask about a past self | `thenme/references/profiling-protocol.md` |
| Temporal filtering and validation checklist | `thenme/references/persona-synthesis.md` |
| How every persona behaves | the **Instructions for the AI** block in `thenme/templates/persona-capsule.md` (copied into every capsule, because the capsule must work without the skill) |
| Documentary research and source types | `thenme/references/historical-research.md` |
| Two-persona levels, moderator and research mode | `thenme/references/two-persona-encounter.md` |
| Host isolation steps | `thenme/references/handoff.md` |
| Host voice setup for interviews | `interview/references/voice.md` |
| Platform facts with sources | `docs/platform-compatibility.md` |
