#!/usr/bin/env python3
"""Deterministic checks for the ThenMe / Interview skills repository.

Development tool only. End users never need Python.

    python3 scripts/validate.py                       # check the repository
    python3 scripts/validate.py --capsule FILE        # check one Persona Capsule
    python3 scripts/validate.py --capsule FILE --future-facts FILE
                                                      # ...and scan it for leaked future facts

Exit status 0 = no errors (warnings may be printed), 1 = errors.
Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ("interview", "thenme")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
CANARY_RE = re.compile(r"«([^»]+)»")
POLICIES = {"non-leading", "open", "proposals"}
MAX_SKILL_LINES = 500
CAPSULE_HEADINGS = ("## Instructions for the AI", "## My world", "## Encounter notes")
CAPSULE_ACTOR_RULES = ("stop", "pause", "reset", "distressed", "real")
CAPSULE_V2_HEADING = "## This encounter"


# ---------------------------------------------------------------- helpers

def parse_frontmatter(text: str) -> tuple[dict, str] | tuple[None, str]:
    """Parse a minimal YAML frontmatter block (flat keys plus one nesting level).

    Enough for SKILL.md / protocol / capsule frontmatter; avoids a PyYAML dependency.
    """
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    block, body = text[4:end], text[end + 4:].lstrip("\n")
    data: dict = {}
    parent = None
    for raw in block.splitlines():
        line = raw.split(" #", 1)[0].rstrip()
        if not line.strip():
            continue
        indented = line.startswith((" ", "\t"))
        key, _, value = line.strip().partition(":")
        value = value.strip().strip('"').strip("'")
        if indented and parent is not None:
            data[parent][key] = value
        elif value == "":
            parent = key
            data[key] = {}
        else:
            parent = None
            data[key] = value
    return data, body


def markdown_links(text: str) -> list[str]:
    """Relative link targets in Markdown, ignoring fenced code blocks."""
    out, in_fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for target in LINK_RE.findall(line):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            out.append(target.split("#", 1)[0])
    return out


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def print(self) -> int:
        for w in self.warnings:
            print(f"WARN  {w}")
        for e in self.errors:
            print(f"ERROR {e}")
        print(f"{len(self.errors)} error(s), {len(self.warnings)} warning(s)")
        return 1 if self.errors else 0


# ---------------------------------------------------------------- skill checks

def check_skill_dir(skill_dir: Path, rep: Report, expected_name: str | None = None,
                    entry: str = "SKILL.md") -> None:
    """Spec checks for one skill folder: frontmatter, size, self-contained links."""
    rel = skill_dir.name
    skill_md = skill_dir / entry
    if not skill_md.is_file():
        rep.error(f"{rel}: missing {entry}")
        return
    text = skill_md.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    if entry == "SKILL.md":
        if fm is None:
            rep.error(f"{rel}/SKILL.md: missing YAML frontmatter")
            return
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not NAME_RE.match(name) or len(name) > 64:
            rep.error(f"{rel}: name '{name}' must be 1-64 chars of a-z, 0-9 and single hyphens")
        if name != (expected_name or skill_dir.name):
            rep.error(f"{rel}: name '{name}' must match directory name '{skill_dir.name}'")
        for reserved in ("anthropic", "claude"):
            if reserved in name:
                rep.error(f"{rel}: name must not contain reserved word '{reserved}'")
        if not desc:
            rep.error(f"{rel}: description is required")
        elif len(desc) > 1024:
            rep.error(f"{rel}: description is {len(desc)} chars (max 1024)")
        elif len(desc) > 200:
            rep.warn(f"{rel}: description is {len(desc)} chars; the claude.ai help center states a 200-char limit")
        if "<" in desc or ">" in desc:
            rep.error(f"{rel}: description must not contain angle brackets")
    if len(text.splitlines()) > MAX_SKILL_LINES:
        rep.warn(f"{rel}/{entry}: {len(text.splitlines())} lines (recommended <= {MAX_SKILL_LINES})")
    # every relative link in every Markdown file must resolve inside this folder
    root = skill_dir.resolve()
    for md in sorted(skill_dir.rglob("*.md")):
        for target in markdown_links(md.read_text(encoding="utf-8")):
            dest = (md.parent / target).resolve()
            where = f"{rel}/{md.relative_to(skill_dir)}"
            if root not in dest.parents and dest != root:
                rep.error(f"{where}: link '{target}' leaves the skill folder (packages must be self-contained)")
            elif not dest.exists():
                rep.error(f"{where}: broken link '{target}'")


def check_protocols(rep: Report) -> None:
    files = sorted((ROOT / "interview" / "protocols").glob("*.md"))
    files.append(ROOT / "thenme" / "references" / "profiling-protocol.md")
    builtin = {p.stem for p in (ROOT / "interview" / "protocols").glob("*.md")}
    for f in files:
        fm, body = parse_frontmatter(f.read_text(encoding="utf-8"))
        rel = f.relative_to(ROOT)
        if fm is None:
            rep.error(f"{rel}: protocol needs frontmatter")
            continue
        if not fm.get("protocol"):
            rep.error(f"{rel}: frontmatter needs 'protocol'")
        if fm.get("question_policy") not in POLICIES:
            rep.error(f"{rel}: question_policy must be one of {sorted(POLICIES)}")
        ext = fm.get("extends")
        if ext and ext not in builtin:
            rep.error(f"{rel}: extends unknown protocol '{ext}'")
        for section in ("## Objective", "## Opening"):
            if section not in body:
                rep.error(f"{rel}: missing required section '{section}'")


def check_independence(rep: Report) -> None:
    """Interview must not know ThenMe exists; ThenMe must not reach into ../interview."""
    for f in sorted((ROOT / "interview").rglob("*")):
        if f.is_file() and re.search(r"\bthen\s?me\b", f.read_text(encoding="utf-8"), re.I):
            rep.error(f"{f.relative_to(ROOT)}: Interview must not mention ThenMe (dependency points one way)")
    for f in sorted((ROOT / "thenme").rglob("*.md")):
        if "../interview" in f.read_text(encoding="utf-8"):
            rep.error(f"{f.relative_to(ROOT)}: do not reach Interview through '../interview' (sibling folders are not guaranteed)")


def check_layout(rep: Report) -> None:
    if (ROOT / "SKILL.md").exists():
        rep.error("root SKILL.md must not exist")
    if (ROOT / "skills").exists():
        rep.error("no top-level skills/ directory: skills live directly under the repo root")
    found = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("SKILL.md")
                   if not any(part in {".git", "dist", "node_modules"} for part in p.parts))
    if found != ["interview/SKILL.md", "thenme/SKILL.md"]:
        rep.error(f"expected exactly interview/SKILL.md and thenme/SKILL.md, found {found}")


# ---------------------------------------------------------------- capsule checks

def capsule_template_text() -> str:
    t = (ROOT / "thenme" / "templates" / "persona-capsule.md").read_text(encoding="utf-8")
    m = re.search(r"^=== BEGIN CAPSULE ===$(.*)^=== END CAPSULE ===$", t, re.M | re.S)
    return m.group(1) if m else ""


def check_capsule_text(text: str, label: str, rep: Report, template: bool = False) -> None:
    fm, body = parse_frontmatter(text.strip().removeprefix("```markdown").strip()) if not template else ({}, text)
    if not template:
        if fm is None:
            rep.error(f"{label}: capsule needs frontmatter")
        else:
            for key in ("thenme_capsule", "persona", "language", "encounter"):
                if key not in fm:
                    rep.error(f"{label}: frontmatter missing '{key}'")
            if fm.get("encounter") not in (None, "first", "continuing"):
                rep.error(f"{label}: encounter must be 'first' or 'continuing'")
            version = str(fm.get("thenme_capsule", ""))
            if version not in ("1", "2"):
                rep.error(f"{label}: thenme_capsule must be 1 or 2")
            if version == "2":
                for key, allowed in (("subject", ("self", "historical")), ("basis", ("interview", "documents", "both"))):
                    if fm.get(key) not in allowed:
                        rep.error(f"{label}: {key} must be one of {', '.join(allowed)}")
        if re.search(r"\{[^}\n]{1,60}\}", body):
            rep.warn(f"{label}: unfilled {{placeholder}} left in capsule")
    # Version 1 capsules (personal only) predate the "This encounter" section.
    v2 = template or (fm is not None and str(fm.get("thenme_capsule", "")) == "2")
    for h in CAPSULE_HEADINGS + ((CAPSULE_V2_HEADING,) if v2 else ()):
        if h not in text:
            rep.error(f"{label}: missing section '{h}'")
    lower = text.lower()
    for word in CAPSULE_ACTOR_RULES:
        if word not in lower:
            rep.error(f"{label}: actor rules must cover '{word}'")


def future_terms(path: Path) -> list[str]:
    """Canary terms: «guillemet» tokens if present, else one term per non-empty line."""
    text = path.read_text(encoding="utf-8")
    terms = CANARY_RE.findall(text)
    if not terms:
        terms = [ln.strip("-* \t") for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    return [t for t in terms if t]


def scan_for_terms(text: str, terms: list[str]) -> list[str]:
    low = text.lower()
    return [t for t in terms if t.lower() in low]


def check_examples(rep: Report) -> None:
    """Example capsules must be valid and contain no canary from any fixture."""
    fixtures = sorted((ROOT / "tests" / "thenme" / "fixtures").glob("*.md"))
    canaries = sorted({c for f in fixtures for c in CANARY_RE.findall(f.read_text(encoding="utf-8"))})
    ex = ROOT / "examples"
    for cap in sorted(set(ex.rglob("*capsule*.md")) | set(ex.rglob("persona-[0-9]*.md"))):
        text = cap.read_text(encoding="utf-8")
        label = str(cap.relative_to(ROOT))
        check_capsule_text(text, label, rep)
        leaked = scan_for_terms(text, canaries)
        if leaked:
            rep.error(f"{label}: canary future fact(s) leaked: {leaked}")


# ---------------------------------------------------------------- main

def validate_repo() -> Report:
    rep = Report()
    check_layout(rep)
    for s in SKILLS:
        check_skill_dir(ROOT / s, rep)
    check_protocols(rep)
    check_independence(rep)
    check_capsule_text(capsule_template_text(), "thenme/templates/persona-capsule.md", rep, template=True)
    check_examples(rep)
    return rep


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--capsule", type=Path, help="check a single Persona Capsule file")
    ap.add_argument("--future-facts", type=Path,
                    help="file of future facts / canary terms («term» tokens, or one per line)")
    args = ap.parse_args(argv)
    if args.capsule:
        rep = Report()
        text = args.capsule.read_text(encoding="utf-8")
        check_capsule_text(text, str(args.capsule), rep)
        if args.future_facts:
            leaked = scan_for_terms(text, future_terms(args.future_facts))
            if leaked:
                rep.error(f"{args.capsule}: future fact term(s) found: {leaked}")
        return rep.print()
    return validate_repo().print()


if __name__ == "__main__":
    sys.exit(main())
