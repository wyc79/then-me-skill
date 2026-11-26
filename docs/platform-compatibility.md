# Platform compatibility

What each host supports, as far as official documentation shows on **2026-11-24**. Host features change often, so re-check the linked sources before relying on a row.

**Classification:** ✅ Documented and supported · 🟡 Supported with limitations · ❌ Unsupported · ❔ Unverified (docs silent or contradictory) · ✋ Requires manual user action.
**Tested:** ✔ tested by this project (how is noted) · — not tested, documentation only.

Almost nothing here has been tested in a live consumer app. Testing in the ChatGPT and Claude apps needs real accounts and spoken interaction, so it is listed under [Pending manual verification](#pending-manual-verification).

## Agent Skills specification

Source: [agentskills.io/specification](https://agentskills.io/specification), [best practices](https://agentskills.io/skill-creation/best-practices), `skills-ref` validator source.

| Rule | How this repo complies |
|---|---|
| `name`: 1–64 chars, `a-z0-9-`, no leading, trailing or double hyphen, **matches the folder name** | `interview`, `thenme` (checked by `scripts/validate.py`) |
| `description`: 1–1024 chars | Both are under 200 chars, because the claude.ai help center states a 200-char limit while other Anthropic docs say 1024 |
| Only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools` are allowed | Uses `name`, `description`, `license` and `metadata.version` only |
| Any extra directories are allowed. `scripts/`, `references/` and `assets/` are conventions | Uses `references/`, `templates/` and `protocols/` |
| `SKILL.md` under about 500 lines and 5k tokens. References one level deep | Both SKILL.md files are far below this |
| **No way to declare a dependency on another skill** (open proposals agentskills #110 and #485) | ThenMe ships with Interview bundled (see [architecture.md](architecture.md)) |

## Installers and coding agents

| Feature | Status | Tested | Source / notes |
|---|---|---|---|
| `npx skills add <repo> --list` finds root-level `interview/` and `thenme/` | ✅ | ✔ `skills@latest` on a local clone, 2026-11-24: "Found 2 skills" | [vercel-labs/skills](https://github.com/vercel-labs/skills). A root `SKILL.md` would stop discovery, so this repo has none. |
| `npx skills add <repo> --skill '*' -a claude-code` installs both with all files, including `protocols/` | ✅ | ✔ into a scratch project's `.claude/skills/`, 2026-11-24 | Every file copied |
| `--skill thenme` alone pulls in Interview | ❌ | — | No dependency resolution. Source ThenMe then tells the user to install Interview. |
| Claude Code: skills in `~/.claude/skills` or `.claude/skills`, invoked by the Skill tool. Subagents start with a fresh context | ✅ | ✔ subagents used as clean-context actors in this repo's evaluations | [code.claude.com/docs/en/skills](https://code.claude.com/docs/en/skills), [sub-agents](https://code.claude.com/docs/en/sub-agents) |
| Codex: `.agents/skills` | ✅ | — | [learn.chatgpt.com/docs/build-skills](https://learn.chatgpt.com/docs/build-skills). Descriptions get truncated when many skills are installed, so trigger words come first. |
| Hermes Agent: GitHub installs copy only files that SKILL.md references, under `references/`, `templates/`, `scripts/`, `assets/` and `examples/` | 🟡 | — | [Hermes skills docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills). Interview's `protocols/` may be dropped by `hermes skills install`, so use `npx skills add … -a hermes-agent`, which copies everything. |
| Gemini CLI, GitHub Copilot, Cursor | ✅ / 🟡 | — | Standard Agent Skills folders. Cursor imports from GitHub only via plugins. |

## Claude consumer apps (web, desktop, mobile)

Sources: [Use skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude), [Create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), [claude.com/docs/skills/how-to](https://claude.com/docs/skills/how-to), [Voice mode](https://support.claude.com/en/articles/11101966-use-voice-mode), [Memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context), [Incognito](https://support.claude.com/en/articles/12260368-use-incognito-chats), [Personalization](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features).

| Feature | Status | Tested | Notes |
|---|---|---|---|
| Upload a custom skill ZIP (Customize › Skills › + › Create skill › Upload a skill) | ✅ ✋ | — | The ZIP's single top-level entry must be the skill folder (`thenme/SKILL.md`). `scripts/package.py` builds exactly that, which the unit tests check. |
| Requires "Code execution and file creation" | ✅ ✋ | — | On by default for Free, Pro, Max and Ultra |
| Plan eligibility | ❔ | — | The help center says Free and up. claude.com/docs says Pro and up. |
| Description limit | ❔ | — | The help center says 200 chars, claude.com/docs says 1024. Ours are under 200. |
| Several skills installed and used together | ✅ | — | "Claude can use more than one in a conversation" |
| **One skill explicitly referencing another** | ❌ | — | "skills can't explicitly reference other skills". That is why `thenme.zip` bundles Interview. |
| Skills in **voice mode** | ❔ | — | Not documented |
| Voice keeps the text chat's context | ✅ | — | "Your previous context carries over" |
| Voice transcript saved to the chat | ✅ | — | |
| Memory on by default. New chats inherit it | ✅ | — | Settings › "Generate memory from chats" |
| **Memory off for one chat** (+ › Memory, before the first message) | ✅ ✋ | — | No memory used or saved, no past-chat search. Can be combined with voice ("turn memory off first, then tap the voice button"). |
| **Incognito chat**: no memory, not saved, outside projects only | ✅ ✋ | — | **Account Instructions and custom styles still apply.** In the new Claude experience, incognito can't run code or create files, so skills likely don't run there. Paste the capsule as text. |
| Project memory isolation ("Use account memory" off) | ✅ ✋ | — | |
| A skill opening a new chat or subagent by itself | ❌ ✋ | — | The user opens the new chat |
| File creation and download | 🟡 | — | Markdown download not specifically documented. Fallback: copy the capsule text. |

## ChatGPT consumer app

Sources: [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt), [build-skills](https://learn.chatgpt.com/docs/build-skills), [GPT retirement FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq), [ChatGPT Voice](https://help.openai.com/en/articles/20001274-chatgpt-voice), [Temporary Chat](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt), [Memory](https://help.openai.com/en/articles/8590148-memory-in-chatgpt), [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

| Feature | Status | Tested | Notes |
|---|---|---|---|
| Upload skills (Plugins › Skills › Create › Upload) on **Business, Enterprise, Healthcare, Edu** | ✅ ✋ | — | ChatGPT scans skills before enabling them. Upload file format (ZIP layout) is not documented. |
| Skills on **Free, Go, Plus, Pro** | ❔ | — | The help article lists only workspace plans. The pricing page says "Skills: Yes" for personal plans, which is ambiguous. |
| Standalone skills in the ChatGPT desktop app (from `~/.agents/skills`) | 🟡 | — | Desktop only |
| Custom GPTs as a fallback | ❌ | — | "New GPT creation is unavailable on personal ChatGPT accounts". GPTs retire on 2026-12-11. |
| **Projects** (instructions plus files) as a fallback | ✅ ✋ | — | Project instructions "override your global custom instructions". Upload `thenme-portable.md` as a project file. |
| Voice inside a chat, switching text ↔ voice | ✅ | — | "ChatGPT can respond in Voice without starting a separate chat" |
| Voice with Projects (instructions, sources) | ✅ | — | Release notes, 2026-08-07 |
| Voice with installed skills | ❔ | — | Plugins are documented, skills specifically are not |
| Voice transcript added to the chat | ✅ | — | "not verbatim records" |
| **Temporary Chat → Unpersonalized**: no memory, custom instructions or plugins | ✅ ✋ | — | Chosen before the first message |
| Voice in Temporary Chat | ❔ | — | |
| **Project-only memory** | ✅ ✋ | — | Saved memories not referenced. Odd prerequisite: memory settings must be on. |
| A skill opening a new chat by itself | ❌ ✋ | — | |

## What this means for each skill

| | Interview | ThenMe |
|---|---|---|
| **Install (Claude app)** | Upload `interview.zip` | Upload `thenme.zip` (Interview is inside) |
| **Install (ChatGPT, workspace plans)** | Upload as a skill (format unverified) | Same |
| **No skill support** (ChatGPT personal plans, other chat apps) | Attach `interview-portable.md` to a chat or Project | Attach `thenme-portable.md` to a chat or Project |
| **Coding agents** | `npx skills add <repo> --skill interview` | `npx skills add <repo> --skill '*'` (installs both, composed) |
| **Voice** | Start in text, then switch to voice in the same chat | Interview by voice as for Interview. Encounter: paste the capsule in an isolated chat, then switch to voice. |
| **Isolation for the encounter** | n/a | Claude: Incognito, or a chat with Memory off. ChatGPT: Temporary Chat (Unpersonalized), or a Project with project-only memory. See [handoff.md](../thenme/references/handoff.md). |

## Two-persona encounters and multi-speaker voice (checked 2026-11-25)

For the self-to-self extension ([two-persona-encounter.md](../thenme/references/two-persona-encounter.md)). Labels: **D** documented, **O** forum evidence only, **U** undocumented.

| | ChatGPT | Claude apps | Claude Code | Codex | Gemini |
|---|---|---|---|---|---|
| **Level 1**: one model voices both, in one chat | D yes: an ordinary chat. Voice uses one voice. | D yes: an ordinary chat. One voice. | D yes, text only. Voice is dictation, with no spoken replies. | D yes | D yes in the app. Gems don't work in Live. |
| **Level 2**: two chats, the user relays | D yes. Use two Temporary Chats or separate Projects: chats in one Project can reference each other. | D yes. Memory off per chat. Chats in one project share its memory. | D yes. Separate sessions can message each other (`SendMessage`), which can automate the relay. | D yes, separate threads | D yes. Memory is account-wide; turning it off per chat is U. |
| **Level 3**: kept-alive agents | D no in chat. Group chats can't be created since 2026-07-09. GPTs retire 2026-12-11. | D no in chat. Sub-agents exist only in Cowork, coordinated by Claude, not user-addressable. | D yes: a subagent can be resumed with `SendMessage` and keeps its history. Subagents load the CLAUDE.md hierarchy unless `omitClaudeMd` is set. Agent teams are experimental. | D yes: `spawn_agent`, `send_input`, `resume_agent`. What subagents inherit from AGENTS.md is U. | App: announced only (U). Antigravity CLI: D yes. |
| **Several speakers in one voice reply** | U. Live is built for one-on-one. A 2026-11-14 forum request for mid-session voice switching suggests it's absent (O). | U | D no (no spoken output) | U | U for Live |
| **A different voice per persona** | U per chat or Project. The voice setting is global, and changing it mid-conversation starts a new call. | U. The setting is global. | D no | D global ("for future conversations") | D global ("applies to all Gemini Apps features") |

What follows for the design:
- **In voice, both personas share one voice.** Speakers are told apart by plain spoken cues, not bracket labels. Markup can be read aloud: OpenAI staff called ChatGPT Read Aloud speaking "open quote… close quote" expected behaviour (O). How Claude voice treats labels is U.
- **Level 3 exists only in coding agents.** Consumer users get Level 1, or Level 2 by copying.
- **Isolation can leak through projects and instruction files.** Never put two persona chats in one project. Start Level 3 actors where no personal instruction files apply.
- **Relays can be paraphrased.** The Claude Agent SDK documents that the parent "may summarize" a subagent's report, so the protocol requires word-for-word relay.
- **Also new:** the Gemini app now accepts uploaded skills (`SKILL.md`, a folder or a zip) for users 18 and over. Whether skills run in Gemini Live is U.

Sources (all opened 2026-11-25):
- ChatGPT: [Voice](https://help.openai.com/en/articles/20001274-chatgpt-voice), [voice retirement](https://help.openai.com/en/articles/20001638-retiring-advanced-and-standard-voice-in-chatgpt), [group chats](https://help.openai.com/en/articles/12703475), [GPT mentions](https://help.openai.com/en/articles/8908924-what-is-the-mentions-feature-for-gpts), [GPT retirement](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq), [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), [Memory](https://help.openai.com/en/articles/8590148-memory-in-chatgpt), [voice-switching request](https://community.openai.com/t/character-aware-voice-switching/1416417), [Read Aloud quotes](https://community.openai.com/t/tts-reads-quotation-marks-aloud-open-quote-close-quote-when-the-sentence-is-formatted-as-a-blockquote/1394874).
- Claude apps: [voice mode](https://support.claude.com/en/articles/11101966-use-voice-mode), [memory and projects](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context), [Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), [plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude).
- Claude Code: [sub-agents](https://code.claude.com/docs/en/sub-agents), [agent teams](https://code.claude.com/docs/en/agent-teams), [cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging), [Agent SDK subagents](https://code.claude.com/docs/en/agent-sdk/subagents), [voice dictation](https://code.claude.com/docs/en/voice-dictation).
- Codex: [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [config reference](https://learn.chatgpt.com/docs/config-file/config-reference), [slash commands](https://learn.chatgpt.com/docs/cli/slash-commands).
- Gemini: [skills](https://support.google.com/gemini/answer/17094296), [voice](https://support.google.com/gemini/answer/15277943), [Live](https://support.google.com/gemini/answer/15274899), [memory](https://support.google.com/gemini/answer/16598469), [Antigravity subagents](https://antigravity.google/docs/subagents/), [Gemini CLI subagents](https://geminicli.com/docs/core/subagents/), [Gemini CLI transition](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/).

## Pending manual verification

These need a real account and, for voice, a real spoken session. [evaluation.md](evaluation.md#manual-consumer-tests) has the test script.

1. Claude: does uploading `interview.zip` and `thenme.zip` succeed (Free and paid plans)?
2. Claude: does an enabled skill stay active after switching an ongoing chat to voice? Does it trigger when the chat *starts* in voice?
3. Claude: can voice be used in an incognito chat? Do account Instructions and styles interfere with the capsule persona?
4. ChatGPT (personal plans): is skill upload available? What file format does it accept?
5. ChatGPT: does voice work in a Temporary Chat (Unpersonalized)? Does a Project with project-only memory carry the capsule into voice?
6. Both apps: can they produce a downloadable `.md` capsule, including in isolated modes?
7. Both apps: does a fresh isolated chat show any sign of global memory? (Blind check: paste the capsule, then ask what it knows about the person's life after the target year.)
8. Hermes: does `hermes skills install` drop `interview/protocols/`?
9. Both apps, voice: in a Level 1 two-persona encounter, can a listener tell the speakers apart? Are labels or brackets read aloud?
10. Level 2: do two Temporary Chats (ChatGPT), or two Memory-off chats (Claude), stay fully separate?
