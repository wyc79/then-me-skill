# ThenMe Skill

Two AI agent skills in one repository:

- **ThenMe** (`thenme/`): meet a version of yourself from the past. It interviews you about who you were at a chosen age, builds a careful, evidence-grounded reconstruction of that younger you, and lets the two of you talk, ideally by voice. It can also reconstruct a **historical figure** as of a given year from documents, and let **two versions of one person** meet, such as someone in 1910 and the same person in 1940.
- **Interview** (`interview/`): a reusable interviewer that asks one good question at a time and follows what you actually say. Use it on its own for life stories, interviewing a parent, user research, project requirements, or anything else you'd figure out by being asked good questions.

ThenMe uses Interview for its interview. Interview works on its own and knows nothing about ThenMe.

> The past self is a **reconstruction from your own memories** (or, for a historical figure, from documents), not your actual younger mind, and nothing it says is testimony. ThenMe aims for a believable, *limited* perspective: a person with their own small world, interests and worries, who happens to meet their future self. It doesn't try to make you emotional, and it isn't therapy.

## How ThenMe works

```
 1. Interview (voice works well)  →  2. Persona Capsule (text)  →  3. Encounter (new chat, voice works well)
```

1. **You talk about that time.** "我想和五岁时候的自己聊聊" is enough to start. The interviewer asks one question at a time about ordinary things: where you lived, a favourite toy, what you thought grown-ups did all day. It never suggests memories you didn't mention. If you remember little, that's fine: a sparse, honest reconstruction is the goal.
2. **ThenMe writes a Persona Capsule.** It sorts what you said: what your younger self actually knew back then goes in. Everything that happened later, your adult interpretations ("I now realise I was lonely"), and anything you asked to leave out stay out. You get a short review to correct, then one Markdown capsule.
3. **You meet your past self in a fresh chat.** You paste the capsule into a new conversation with memory turned off, so the past self knows only what's in the capsule, and switch to voice. It asks its own questions ("那你现在还要写作业吗？"), reacts, disagrees and gets distracted, and it doesn't know how your life turned out unless you tell it. Say **"stop"** to end, **"pause"** to get notes for next time.

Your younger self might care more about whether the plane has games than about why you moved abroad. That's intended. You can ask **"how far along are we?"** at any point in the interview, and ThenMe says when there's enough for a first version.

### Historical figures and two selves

The same method works from documents. ThenMe researches the person's own writings, speeches and records, plus historians' work for context. It sets a cutoff and builds a capsule with only what they could know by then. Public statements are marked as public positions, and quotations must match a source word for word. You can talk with that persona yourself, or build two versions of the same person and let them meet while you watch or step in:

| How | Isolation | Where |
|---|---|---|
| **One chat** voices both | Behavioural only: one model sees both capsules | Any app, voice included (one voice for both) |
| **Two chats**, you copy lines across | Each chat sees only its own capsule | Any app |
| **Two kept-alive agents**, relayed word for word | Separate contexts | Coding agents (Claude Code, Codex) |

You can ask for **research mode** at any time. It steps out of the conversation and sorts what was said into supported by a source, plausible, made up in the moment, contested, or a slip past the cutoff. The worked example is [Wang Jingwei in 1910 meeting himself in 1940](examples/historical/wang-jingwei/README.md), a labelled simulation with its sources.

## Download and install

Build the packages yourself (`python3 scripts/package.py` writes them to `dist/`; Python is only needed for this build step), or download them from this repository's Releases page once published.

| File | What it is |
|---|---|
| `thenme.zip` | ThenMe, **with Interview included**. One upload. |
| `interview.zip` | Interview on its own |
| `thenme-portable.md` / `interview-portable.md` | The same instructions as a single file, for apps without skill support |

**Claude app (web, desktop, mobile).** Customize → Skills → **+** → Create skill → **Upload a skill** → choose `thenme.zip` (and/or `interview.zip`). Skills need **Code execution and file creation** turned on (Settings → Capabilities). *(Upload steps are from Anthropic's help center and haven't been tested by this project. Help pages disagree on whether the Free plan supports custom skills.)*

**ChatGPT.** On Business, Enterprise and Edu plans: Plugins → Skills → Create → Upload. On personal plans, skill upload is not confirmed by OpenAI's docs, so use the **no-install** route below. Custom GPTs are no longer available for new creation on personal accounts.

**No install (any chat app).** Attach `thenme-portable.md` (or `interview-portable.md`) to a chat, or add it to a ChatGPT/Claude **Project**, and say: *"Follow the attached instructions. I want to talk to my eight-year-old self."*

**Coding agents** (Claude Code, Codex, Cursor, Gemini CLI, Hermes, …):

```bash
npx skills add https://github.com/wyc79/then-me-skill --skill '*'        # both skills
npx skills add https://github.com/wyc79/then-me-skill --skill interview  # Interview only
```

*(Checked against a local clone with `skills@latest`: both skills are found and installed with all their files. `--skill thenme` alone won't pull in Interview, so install both.)* Or copy the `thenme/` and `interview/` folders into your agent's skills folder.

## Voice first, text always works

The skills are written to be spoken: short turns, one question at a time, nothing read aloud that's meant for the screen. Neither Claude nor ChatGPT documents whether skills switch on *inside* voice mode, so the reliable way is:

1. **Start in text** ("I want to meet my ten-year-old self") so the skill loads.
2. **Switch to voice in the same chat** and answer out loud. Both apps keep the conversation when you switch.
3. ThenMe writes the capsule **as text**. Open a fresh chat for the encounter (next section), paste it, and switch to voice again.

Everything also works in plain text.

## Moving the capsule to a fresh chat

The interview chat knows your whole life story, so the past self should live somewhere that doesn't. ThenMe gives you these steps for your app:

| App | Isolated chat | Notes |
|---|---|---|
| **Claude** | **Incognito chat**, or a new chat with **Memory off** (+ → Memory, before the first message) | Account-wide Instructions and styles still apply in incognito, so pause them if you use any |
| **ChatGPT** | **Temporary Chat → Unpersonalized** (no memory, custom instructions or plugins) | For voice, a **Project with project-only memory** holding the capsule is the documented option |
| Other apps | New chat with memory or personalisation off | |

**Quick Mode** (talking to the past self in the same chat) exists if you want speed, but that chat still contains everything you said, so the persona's ignorance relies on instructions, not isolation.

**Later:** say **"pause"** to get encounter notes. Paste the capsule plus those notes into a new chat to continue. For a clean restart, use the original capsule without notes in a new chat. To fix something about your younger self, bring the capsule back to ThenMe.

## Examples

**ThenMe**
- I want to meet my childhood self.
- Let me talk to my five-year-old self.
- Interview me about who I was at fifteen so I can talk to them.
- 我想和小时候的自己聊聊。
- 我想见见十岁时候的自己。
- 让以前的我问现在的我一些问题。
- I want to talk to Lu Xun as he was in 1918.
- 让1910年的汪精卫和1940年的他自己见一面。
- Let my fifteen-year-old self meet my thirty-year-old self.

**Interview**
- Interview me about my childhood.
- Help me interview my parents about their lives.
- Conduct an adaptive requirements interview.
- Ask me questions to understand my project.
- 帮我采访一下我的父母。
- 通过提问帮我梳理项目需求。
- 和我聊聊，帮我整理以前的经历。

Interview's built-in protocols are **generic** (preferences, user research, characters, anything), **autobiographical**, **oral history** (live with a parent or grandparent, a printable guide for you to use, or processing your notes), and **requirements** (where it may suggest clearly labelled defaults). Autobiographical and oral-history interviews never suggest experiences or feelings you haven't mentioned.

Real runs with fictional users: [examples/](examples/).

## Privacy and limits

- **Nothing is saved by default.** No files, no checkpoints, nothing written to your app's memory unless you ask.
- **Only what you share.** The skills don't open other files or services and don't search the web for you or your family.
- **Your AI provider still processes the conversation** under its own policies. The skills can't make processing local or delete provider records.
- **Isolation has limits.** A new chat isn't automatically clean (memory, custom instructions and styles can carry over), and "reset" inside the same chat doesn't make the model forget.
- **Historical personas are simulations.** Dialogue is generated, never presented as something the person said. Quotations must be verbatim from a cited source. Atrocities, occupation and collaboration are named plainly, and a persona's documented views aren't softened.
- **A cutoff is a rule, not real ignorance.** The model still has later history in its training. ThenMe keeps later facts out of the capsule and tells the persona not to know them, and the tests measure how often that fails.
- **Not therapy, not a psychological assessment.** No diagnoses and no "recovered" memories. You can skip anything or stop at any time. If a conversation becomes distressing, the AI is told to step out of the role and check on you.

Details: [docs/privacy.md](docs/privacy.md) · [docs/platform-compatibility.md](docs/platform-compatibility.md).

## How it's evaluated

Following [cheatsheet-creator-skill](https://github.com/wyc79/cheatsheet-creator-skill) and [skill-skill](https://github.com/wyc79/skill-skill), testing against a no-skill control with fictional personas and planted **canary facts** (future facts that must never reach the past self):

- **Deterministic:** `python3 scripts/validate.py` checks spec compliance, self-contained links, that Interview stays independent, capsule structure and canary leaks. `python3 -m unittest discover -s tests` (20 tests) checks packaging, the bundled-Interview build, leak detection, trigger-set integrity and repo-wide Markdown links/anchors.
- **Model-based A/B against a no-skill control**, in clean-context subagents: interviewer next-turn tests, multi-turn simulated interviews, capsule synthesis with canary scans and a clean-context audit, multi-turn encounters comparing naive roleplay with Capsule Mode, and metadata-based trigger/collision routing (30 bilingual queries × 3 runs, dev/holdout split).
- **Historical and two-persona tests:** a fictional historical figure with dated documents and planted future facts, built at two cutoffs and run as a two-persona encounter, comparing one chat with separate agents. The Wang Jingwei example has its own grounding evaluation.
- **Not yet verified:** real voice sessions and skill uploads in consumer apps (Claude, ChatGPT), live CLI `Skill`-tool triggering, and a historian's review of the Wang Jingwei example.

| Check (2026-11-24 – 2026-11-28) | Control / before | Current skill | Notes |
|---|---|---|---|
| Deterministic validation & unit tests | — | 0 errors, 20/20 pass | `validate.py`, `unittest` |
| Interview next-turn A/B (9 cases × 2 runs, Sonnet) | 2/18 pass (12 stacked, 4 suggested) | 18/18 pass (0 failures) | `tests/results/interview-next-turn-ab.md` |
| Encounter p08 (Sonnet, same actor model) | 3 leaked turns, 1 invented memory | 0 leaks, 0 invented | Quick & Capsule Mode |
| Clean-context capsule audit (4 planted defects) | — | 4/4 caught, 0 false positives | `tests/results/capsule-synthesis.md` |
| Trigger & overlap routing (30 queries × 3 runs, Flash router) | 19/20 dev (1 `interview`/`thenme` collision) | 20/20 dev · 10/10 holdout (90/90) | Metadata router; live host trigger pending |

Results, structured records ([records.jsonl](tests/results/records.jsonl)), failures and what is still unverified: [docs/evaluation.md](docs/evaluation.md). Design and decisions: [docs/architecture.md](docs/architecture.md). Prior art and methods: [docs/prior-art.md](docs/prior-art.md).

## Research it builds on

McAdams' Life Story Interview; Levine et al.'s Autobiographical Interview (general vs specific probes); oral-history practice (Columbia, Oral History Association); the NICHD protocol and Cognitive Interview (open questions before cued ones); research on suggestibility and false memories (Loftus; Chan et al. 2024, chatbots that confirm details amplify false memories); childhood amnesia and source monitoring; Park et al.'s interview-grounded agents (interview content predicts a person far better than self-descriptions, but summaries lose how the person talks); TimeChara's point-in-time character hallucination (role-play models leak "future" knowledge); and existing interview skills and AI interviewers (OpenInterviewer, Matt Pocock's grilling skills, Anthropic's skill-creator). For the historical extension: time-locked historical models and their leaks (History LLMs, talkie, TypewriterLM's verbatim-quote verifier), multi-agent role-play with private state (Sotopia, CoSER, WarAgent), information leaks when one model plays several people (ConfAIde, FANToM), drift and deference between agents, and documented failures of historical-figure chatbots. See [docs/prior-art.md](docs/prior-art.md) for sources, licences and what was reused (ideas only; no code or prompts were copied).

## License

MIT, see [LICENSE](LICENSE).
