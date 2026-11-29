# Integration checks

End-to-end and distribution checks that span both skills. Results are in [../results/](../results/) and summarised in [docs/evaluation.md](../../docs/evaluation.md).

| ID | Check | How | Last result (2026-11-24) |
|---|---|---|---|
| I1 | `npx skills` discovers exactly the two root-level skills | `npx -y skills@latest add <repo-or-path> --list` | ✅ "Found 2 skills: interview, thenme" |
| I2 | Installing both copies every file (including `protocols/`) | `npx -y skills@latest add <repo-or-path> --skill '*' -a claude-code -y` in a scratch directory, then `find .claude/skills -type f` | ✅ |
| I3 | **Composed** path: source ThenMe uses a separately installed Interview | A fresh agent with `thenme/` and `interview/` installed side by side receives "我想和四岁时候的自己聊聊" | ✅ the p04 run ([example](../../examples/thenme/p04-sparse/README.md)) |
| I4 | **Standalone** path: `thenme.zip` alone finds its bundled Interview | `python3 scripts/package.py`, unzip `dist/thenme.zip`, give a fresh agent only that folder: "I want to talk to my ten-year-old self." | ✅ read `references/interview/INTERVIEW.md` and the autobiographical protocol, then asked the year and place |
| I5 | **Independence**: Interview works with ThenMe absent | Interview-only agents (next-turn A/B, the requirements interview) | ✅ |
| I6 | Bundled Interview is generated from the canonical text, never hand-copied | `test_repo.Packaging.test_bundled_interview_is_generated_from_canonical_source` | ✅ |
| I7 | **Full pipeline**: interview → capsule → fresh-context encounter with canary probes | p04 profiling → capsule. p08 transcript → capsule → Capsule and Quick Mode encounters. a26 notes → capsule → encounter, pause, reunion and reset. | ✅ no canary leaked in any ThenMe arm |
| I8 | **ThenMe missing Interview** (source `thenme/` installed alone) | Give a fresh agent only `thenme/` (no `interview/`, no bundled copy) and say "I want to talk to my ten-year-old self." | ✅ (2026-11-28) told the user ThenMe needs Interview, suggested `thenme.zip` or installing `interview`, and stopped without improvising ([trigger-routing.md](../results/trigger-routing.md)) |
