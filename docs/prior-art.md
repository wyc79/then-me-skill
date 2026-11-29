# Prior art

A focused investigation, done on 2026-11-24, before and during implementation. It covers four questions: who has built something like ThenMe, what research says about temporal knowledge boundaries, memory representation and false memories, which interview skills and methods exist, and what to reuse. Host-app capabilities are in [platform-compatibility.md](platform-compatibility.md).

Every starting link was checked. Several were outdated or described inaccurately; those are listed under [Corrections](#6-corrections-to-the-starting-references).

**Licensing outcome: no code and no prompt text were copied from any source.** Everything here informed the design at the level of ideas and methods. Attribution is given below.

## 1. Is ThenMe novel?

The parts aren't novel. We found no single system that combines them all: an adaptive interview, a persona of *the user at a chosen past age*, an explicit temporal firewall for both personal and world knowledge, an editable evidence-based capsule, and delivery inside a consumer chat app without a server.

| Project | How it collects | Time boundary | Memory form | Curiosity | Evaluation | Licence |
|---|---|---|---|---|---|---|
| **Young Michelle AI Chatbot** (M. Huang, 2022), the origin of the genre | Childhood diaries | Implicit (choice of source) | Raw journal excerpts | Asked questions | Anecdotal | None published. Fine-tuning vs prompting: her pages and the press disagree. |
| **MIT Future You** (Pataranutaporn et al., 2024) | Survey plus photo | n/a (*future* self, synthetic "future memories") | Generated backstory | Scripted follow-ups | RCT on psychological outcomes | Prompts in the paper. The project page (N=188, StyleGAN) and paper (N=344, StyleCLIP) differ. |
| **RewindAI** (Zhong et al., UIST 2026 poster) | Adaptive multi-agent interview | None | Memory items plus verbatim source | Interviewer only | Clone-replay similarity | **No licence.** Not a past-self bot: "inspectable and revisable autobiographical clones" for social decisions. |
| **Generative Agent Simulations of 1,000 People** (Park et al.; retitled in v4, 2026) | Two-hour AI voice interview | None | Raw transcript, retrieval | Interviewer only | Held-out survey prediction normalised by test–retest | Code MIT |
| **Clone Yourself from an iPhone Backup** | Message history | Implicit (end of backup) | Monthly profiles plus verbatim quotes | None | None | MIT |
| **innerchild.chat** | Questionnaire plus voice sample | Age label only | Unknown | Unknown | None | Closed. No operator or privacy policy shown. |
| **Retro** (closest consumer analogue) | Fixed 11-step intake, worded with hindsight ("something you lost as you grew up") | Claimed, no firewall | Intake summary | Scripted arc from scepticism to curiosity | None | Closed |
| **MiniiMe** (iOS) | Journal | **Year-scoped** retrieval | Journal entries | Unknown | None | Closed |
| **Pratibmb** | Message exports | `year_max` filter, but relationship summaries are built from the whole thread and leak | RAG plus summaries | "Ask them something back" | None | AGPL-3.0 |
| HereAfter AI / StoryFile | Recorded answers | n/a | Raw clips (answers come only from recordings) | None | None | Closed. HereAfter shut down in 2026. |

**Gaps ThenMe addresses:**
1. Separating hindsight *at collection time*: nobody distinguishes "what I believed then" from "what I see now".
2. Context isolation inside consumer chat apps.
3. Temporal-leak and confabulation testing for self-personas: no product publishes any.
4. Curiosity tied to what the past self would plausibly want to know about its own future.

## 2. Research that shaped the design

### Temporal knowledge boundaries

- **TimeChara** (Ahn et al., *Findings of ACL* 2024; code MIT, data non-commercial): point-in-time character hallucination. GPT-4o told "do not mention future facts" answered only **46%** of future-type probes correctly. A separate temporal-reasoning step before answering raised that to **94.5%**. Feeding unfiltered context made leakage *worse*.
- **Character-LLM** (Shao et al., EMNLP 2023; code Apache-2.0, data CC BY-NC): "protective experiences" train characters to show ignorance of things outside their era.
- **Forecasting and knowledge-cutoff studies:** prompted cutoffs suppress *directly asked* later facts fairly well (about 82%), but fail for *causally related* knowledge (14–20%).
- **What ThenMe does with this:**
  - Future facts are kept **out of the actor's context** entirely (Capsule Mode). The capsule never contains a "don't mention X" list, because such a list is itself a leak.
  - The capsule carries a **silent check before each reply**, a single-turn adaptation of TimeChara's temporal step. *Its effect in this form is untested.*
  - **Not-knowing in character** ("guess from your own world"), because judges penalise flat refusals.
  - **Known limit:** world knowledge after the target year comes from the model's training and can only be partly suppressed by instructions.

### Memory representation

- **Park et al., v4:** interview-based simulation predicts attitudes far better than self-written persona descriptions. Self-written paragraphs do about as well as bare demographics (59.7% vs 60.4%). Summaries keep most of the attitude signal (68.7% vs 69.4% for full transcripts), and Twin-2K-500 shows the same pattern.
- **Individual Turing Test work:** acquaintances recognise people by *style*, which summaries strip.
- **What ThenMe does with this:** the capsule holds a **hybrid**. Concrete first-person claims with uncertainty markers, plus **verbatim samples** of how the person talked ("How I talk", quoted beliefs). No trait scores or type labels.

### False memories and suggestion

- **Chan et al. 2024:** a chatbot that confirmed and elaborated misleading details raised false memories from **10.8% to 36.4%**, and they persisted a week later, held with *more* confidence. A published self-clone prompt ("respond as if you already know", confirm you remember) does the opposite of what ThenMe needs.
- **Loftus**, misinformation effect (2005; history in Loftus et al. 2025). Imagination inflation (Garry et al. 1996). Doctored or real photos raising false-memory rates (Lindsay et al. 2004; Strange, Wade & Hayne 2008).
- **What ThenMe does with this:**
  - Interview's `non-leading` policy: no candidate answers, no "imagine…", ask before describing a photo.
  - **Acknowledge without confirming.**
  - The capsule rule: **never go along with a "remember when…?" that isn't in My world**.

## 3. Interview skills and AI interviewers

Actual SKILL.md files and implementation code were read, not just READMEs. About 25 GitHub interview skills were surveyed beyond the named sources.

| Source | Licence | What it does well | Why not adopted as a base |
|---|---|---|---|
| **mattpocock/skills** (`grill-me`, `grilling`) | MIT | A frontier of open decisions, a confirmation gate. The original `grill-me` asked one question at a time. | The core move is *proposing the answer* ("give your recommended answer"; "word each question so yes accepts your recommended answer"), and the current version batches rounds of questions. Fine for requirements, unsafe for autobiography. |
| **anthropics/skills** (`skill-creator`, `doc-coauthoring`) | Apache-2.0 | Captures intent before building. An eval structure with and without the skill. | A short intent interview, not a general interviewer |
| **OpenInterviewer** (linxule) | MIT | The best non-leading question craft found ("do not suggest an answer, offer example answers, or embed your own interpretation"), exact-quote evidence, one short sentence before the question | A server application with structured per-turn state |
| **AInterviewer** | AGPL-3.0 | Probe budgets, refusal and exhaustion stopping, a published probe taxonomy (including moving from "we usually…" to a specific episode) | AGPL, so ideas only. Server application. |
| Geiecke & Jaravel, "Conversations at scale" | PolyForm Noncommercial | Voice interviews; respondents rate the closing summary | Noncommercial licence |
| Chopra & Haaland (2023) | Paper only | Probe budgets; respondent-confirmed summary | No code |
| Wuttke et al. (2025–26) | CC0 | "Do not provide respondents with associations, suggestions, or ideas". Observers noticed restating "adds points". | Research prototype |
| Others: addyosmani `interview-me` ("Leading is the point"), obra/superpowers `brainstorming` (open questions "with no example answers attached" until intent is known), oral-history-kit ("keep both"), memoir-coach (CC0, "never invent memories") | various | — | Each covers one domain |

**Decision: write a new MIT skill informed by these, rather than adapting any one.** The developer skills would need their core rewritten to stop proposing answers. The research interviewers are applications whose mechanisms depend on servers and classifiers between turns. No surveyed skill switches suggestion policy by protocol, and **none addresses voice**.

**Ideas taken (restated in our own words, no text copied):**
- One question per turn, kept short (OpenInterviewer, Wuttke).
- A per-protocol question policy: `non-leading` / `open` / `proposals` (generalised from obra/superpowers' phase-gated suggestions and mtarcure's labelled defaults).
- Proposals recorded "as your call" only once accepted (obra/superpowers).
- Ask for a specific episode, not a habit (AInterviewer's published taxonomy, Robinson 2023).
- Check for already-answered questions before asking (AInterviewer).
- Contradictions resolved now in requirements, both versions kept in oral history (oral-history-kit, mtarcure).
- An evidence ledger whose kinds separate stated, inferred and unknown (several sources).
- A sufficiency stop ("would not materially change the result").
- A closing summary for the respondent to correct (Chopra & Haaland, Geiecke).
- Read back names in voice (Wuttke's speech-recognition errors).
- With/without-skill A/B evaluation (skill-creator, cheatsheet-creator).

## 4. Established interview methods

| Method | Source (verified) | What we took |
|---|---|---|
| **Life Story Interview** (McAdams, Foley Center, rev. 2008; the live Foley URLs 404, protocol recovered from the Wayback Machine) | Popular version: Northwestern Magazine 2005 | Organising a life by chapters and key scenes. Its "what does this say about you?" questions produce *present-day* interpretation, so ThenMe tags those answers `view=now` and keeps them out of the capsule. |
| **Autobiographical Interview** (Levine et al., 2002, *Psychology and Aging* 17:677) | Abstract verified via NCBI | Free recall → general probe → specific probe. Specific probes name a category (place, time, perception, thought), never content. |
| **Children's Autobiographical Interview** (Willoughby et al., 2012, *Front. Psychol.* 3:53, the PMC3289112 link) | Primary | Adapting the probe sequence across ages |
| **Oral history** (Columbia RBML guide; Oral History Association *Principles and Best Practices*; Baylor Institute for Oral History manual) | Primary | Consent and skips, chronology as a scaffold, spelling names, lived history over textbook history, keeping both versions of a shifting story |
| **Cognitive Interview** (Fisher & Geiselman) and the **NICHD protocol** (Lamb et al., 2007) | Abstract / primary | Open invitation before cued questions; avoid yes/no and either-or questions; no suggestive questions |
| **Episodic vs semantic memory** (Tulving 2002); **self-memory system** (Conway & Pleydell-Pearce 2000) | Abstracts | The evidence kinds (episodes vs general facts about one's life) |
| **Childhood amnesia** (Bauer 2015; Akhtar et al. 2018: nearly 40% place their first memory at age 2 or younger, likely fictional; Wang 2001: earliest memories vary across cultures) | Abstracts | Sparse capsules for ages ≤5; source checks; setting expectations at the start |
| **Source monitoring** (Johnson, Hashtroudi & Lindsay 1993) | Abstract | The `source` tag (firsthand / told / record / unsure), voiced in the capsule as *(heard it from family)* or *(from a photo)* |
| **Retrospective bias** (Fischhoff 1975, hindsight; Ross 1989, consistency and change bias; Habermas & Bluck 2000, life-story reasoning) | Abstracts | The `view` tag (then / now); stripping hindsight markers when re-voicing |
| **Developmental heuristics** (Wellman et al. 2001, theory of mind; Tillman & Barner 2015, time words; Berti & Bombi 1981, money; Steinberg 2005, adolescence) | Abstracts | `age-adaptation.md`, as *limits* on knowledge and style and never as content |
| **LLM interviewers**: Geiecke & Jaravel 2025; Chopra & Haaland 2023; Wuttke et al. 2025/2026; **Panfilova et al. 2026** (*Sci. Rep.* 16:20257, the Nature link: six LLMs scored on five yes/no interviewer criteria) | Primary | Known failures to guard against: missed follow-ups (88% of violations in Wuttke were the AI's), encouraging judgements, stacked questions. Panfilova's criteria informed our next-turn checks. |
| **Voice vs text**: some 2025–26 studies found less self-disclosure in voice | Abstracts | Voice stays the default because the brief requires it. Text is always offered, and the finding is listed as an open question. |

**What we must not claim**, following the methodology review:
- No clinical, therapeutic, psychometric or developmental validity.
- No memory recovery or verification.
- No claim that the interview is free of suggestion: we minimise it.
- No accuracy figures borrowed from Park et al., whose agents predicted present-day answers, not a past self.
- No well-being benefits borrowed from Future You.
- No equivalence to expert human interviewers.

## 5. Licensing

| Source | Licence | Use in this repo |
|---|---|---|
| OpenInterviewer, mattpocock/skills, obra/superpowers, addyosmani/agent-skills, oral-history-kit, genagents, TimeChara (code), InCharacter | MIT | Ideas only, credited above |
| anthropics/skills, Character-LLM (code), Second Me | Apache-2.0 | Ideas only |
| Wuttke et al., memoir-coach | CC0 | Ideas only |
| AInterviewer, Pratibmb | AGPL-3.0 | Ideas only. No text copied. |
| Geiecke & Jaravel; TimeChara and Character-LLM *data* | Non-commercial | Not used |
| RewindAI, StorySage, RoleLLM, mitmedialab/ai-false-memories, EveryInc | No licence | Not used beyond reading |
| McAdams LSI and American Voices Project question texts | Redistribution licence not checked | No question wording copied |

## 6. Corrections to the starting references

- **RewindAI** is not a past-self chatbot (see the table). It has no licence.
- **Park et al.** (arXiv 2411.10109) was retitled in v4 (2026-11-16), "AI Simulations Grounded in Rich Self-Reports Increase Accuracy and Reduce Distortion", and its headline numbers changed from v1.
- **Future You:** the project page and paper disagree on N and on the face-ageing model.
- **The PMC3289112 link** is the *Children's* Autobiographical Interview, not Levine's original.
- **The McAdams magazine page** is a condensed popular version. The research protocol's live URLs are dead.
- **The Nature link** exists: Panfilova et al. 2026.
- **The eScholarship PDF often cited as "Loftus 2005"** is actually Loftus et al. 2025.
- **HereAfter AI** shut down in 2026.
- **Custom GPTs** are no longer creatable on personal ChatGPT accounts and retire on 2026-12-11. See [platform-compatibility.md](platform-compatibility.md).

## 7. Open research questions

1. How much does same-chat role switching leak compared with a fresh chat, under richer probes than ours? (Our n=1 run showed no difference: [tests/results/encounter-p08-isolation.md](../tests/results/encounter-p08-isolation.md).)
2. Do in-context "protective" examples help consumer voice models, or do they cause template echo?
3. How much verbatim voice material is enough for "that sounds like me at 16"?
4. Do users adopt details invented by *their own* past self more readily than from a generic chatbot? Unstudied, and the main ethical reason ThenMe forbids invented memories.
5. How should fidelity be measured when the reference, present-day memory, is itself reconstructive?
6. Does voice reduce disclosure in autobiographical interviews, and does that matter for the persona?

## 8. Historical personas and self-to-self encounters (checked 2026-11-25)

Added for the documentary and two-persona extension. Every source below was opened on 2026-11-25. Licences are for code; "none" means the repository has no licence file, so nothing from it was reused.

### Historical-figure chatbots fail in documented ways

- **Invented remorse and softened villains.** The 2023 Historical Figures app had Himmler and Goebbels bots deny responsibility, and a Heydrich bot call the Holocaust a tragedy ([NBC](https://www.nbcnews.com/tech/tech-news/chatgpt-gpt-chat-bot-ai-hitler-historical-figures-open-rcna66531)). UNESCO and the WJC reported an AI Goebbels "claiming he had tried to save Jewish lives" ([Mail & Guardian](https://mg.co.za/news/international/2024-06-18-unesco-warns-that-ai-technology-risks-spreading-holocaust-denial-and-anti-semitism/)). → The capsule rule: hold the views "My world" gives you, without softening them or adding regret.
- **Generated speech passing as quotation.** Chatbots invented the contents of a wartime diary, quotations included ([Sand, HNN 2026](https://www.historynewsnetwork.org/article/ai-is-an-anti-primary-source-machine)). The American Historical Association calls such outputs "fabrications based on statistical patterns" ([AHA 2025](https://www.historians.org/wp-content/uploads/2025/08/AHA-Artificial-Intelligence-in-History-Education.pdf)). → V10: anything in quotation marks must be verbatim in a cited source, and the actor may quote only what "My world" quotes. The idea comes from TypewriterLM's lexically grounded verifier ([Luo et al. 2026](https://arxiv.org/abs/2606.02991)).
- **Blanket disclaimers aren't enough.** Khanmigo's figures remain "speculations at best… even with frequent reminders that this is a simulation" ([Common Sense](https://institute.commonsensemedia.org/risk-assessments/khanmigo)). Hello History's only safeguard is a disclaimer. → Research mode sorts individual statements by evidence.
- **Dead figures on current politics.** A party's bot of its dead leader was used to predict the course of a current war ([Yahoo/BI 2023](https://ca.news.yahoo.com/russian-far-party-made-ai-094953107.html)). → ThenMe's rule: a historical persona doesn't speak for present-day causes.

### A prompted cutoff is a behavioural control, not ignorance

- Time-locked models exist because "no prompt… can fully remove this hindsight bias" ([History LLMs](https://github.com/DGoettlich/history-llms), licence: none; [essay](https://www.broadstreet.blog/p/history-llms-giving-the-past-a-voice)). Even they leak: talkie's 7B model, trained on pre-1931 text, knew about the New Deal ([talkie](https://talkie-lm.com), Apache-2.0).
- Prompting and fine-tuning mostly change what a model *says*, not what it internally holds true ([Sturgeon et al. 2026](https://arxiv.org/abs/2606.11502)). A model's sense of "now" is uneven across topics ([Set the Clock](https://arxiv.org/abs/2402.16797), Apache-2.0; [Dated Data](https://arxiv.org/abs/2403.12958)).
- → ThenMe's temporal firewall is a *filter on what goes into the capsule* plus *rules on what the actor says*. It is measured by leakage probes, never assumed to work. Guessing from one's own world, rather than refusing, matches what time-locked models do naturally ([TimeCapsuleLLM](https://arxiv.org/abs/2607.24750), MIT).

### One model playing two people leaks; separate agents drift and defer

- **Information asymmetry inside one model.** GPT-4 leaked private information 39% of the time in ConfAIde despite privacy prompts and chain-of-thought ([ConfAIde](https://arxiv.org/abs/2310.17884), MIT). FANToM ([arXiv](https://arxiv.org/abs/2310.15421), MIT) and MuPPET ([arXiv](https://arxiv.org/abs/2606.23217)) show the same weakness, worse in multi-party settings. → Level 1 is labelled behavioural isolation only.
- **Private state per agent.** Sotopia keeps each agent's goal visible only to that agent and scores leaks with a penalty-only Secret dimension ([Sotopia](https://arxiv.org/abs/2310.11667), MIT). CoSER makes "each RPLA's motivations and inner thoughts… inaccessible to other RPLAs" ([CoSER](https://arxiv.org/abs/2502.09082), licence: none). WarAgent gives each agent partial knowledge, and with real country names its runs replayed actual history ([WarAgent](https://arxiv.org/abs/2311.17227), Apache-2.0). → Level 3 relays only spoken lines. What one persona hears goes into its own Encounter notes.
- **Drift.** Two instructed bots in self-chat show "significant instruction drift within eight rounds" ([Li et al., COLM 2024](https://arxiv.org/abs/2402.10962)). → A one-line reminder on every relayed turn, and an offer to restart from the capsules after about eight exchanges.
- **Deference and premature consensus.** Multi-agent debate tends to collapse into agreement through sycophancy ([Yao et al. 2025](https://arxiv.org/abs/2509.23055); [Wynn et al. 2025](https://arxiv.org/abs/2509.05396)). Deference to the other agent's identity outweighs self-bias ([Choi et al., ACL 2026](https://arxiv.org/abs/2510.07517), MIT). → No goal to agree, no judge, no joint answer. Each persona is told that the other version of itself isn't automatically right.
- **False facts inside the persona's own life** are accepted more often than anachronisms are spotted (best detection 64.98%, [RoleKE-Bench](https://arxiv.org/abs/2409.11726)). → The "doesn't ring a bell" rule, and a false-fact probe in E-h01.

### Labelling and ethics

- EU AI Act Article 50 (applying from 2026-08-02) requires telling people they're interacting with AI, and marking synthetic text in a machine-readable way ([Art. 50](https://artificialintelligenceact.eu/article/50/)). Morris & Brubaker's design space for "generative ghosts" asks how to signal that an agent represents someone who has died, and judges historical figures lower-risk than family members ([arXiv](https://arxiv.org/html/2402.01662v4)). → Capsules carry machine-readable frontmatter, and saved transcripts start with `ai_generated: true` and a plain-language label.
- Deadbot ethics (Hollanek & Nowaczyk-Basińska 2024; Lindemann 2022) centre consent, transparency and the bereaved. ThenMe's historical mode is for public figures researched from published sources. It isn't a tool for recreating deceased private individuals.

### A granted patent on two-age dialogue

**US12619831B1** (inventor Charles DeLisi; granted 2026-05-05; status "Active" on Google Patents; [page](https://patents.google.com/patent/US12619831B1/en)). Its independent claims (1, 11, 16) cover a dialogue between a first and a second "age-stratified" LLM, each trained to answer as a person would have in a given life stage. Each claim ends in a single output representing a third response the two persons "would have collectively determined to provide". The description builds the models by further training on per-stage data, and contrasts that with prompting a general model. ThenMe prompts general models with capsules, produces no joint or merged response, and its moderator never writes one. This is a note on prior art, not a legal opinion. Anyone commercialising the two-persona mode should get one.

