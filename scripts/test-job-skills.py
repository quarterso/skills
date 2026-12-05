#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Test the Quarter job skills. Standard library only.

    python3 -I scripts/test-job-skills.py plugins/quarter

Two checks, both run against the files in this repository:

1. Manifest check. examples/job-skills/prompts.json lists one scripted prompt per job skill.
   Every job skill (a SKILL.md with an answer-template marker) must have exactly one case; every
   case must name a real skill, a real example folder with its files, a known tool, and a non-empty
   prompt. A case whose tool is not released yet is marked "deferred", and its skill must tell the
   user it needs that update.

2. Reading check. The answer a person is shown, the block between <!-- answer-template --> and
   <!-- /answer-template --> in each job skill, must read as plain language: no command line, no
   flag, no file path the person has to type, and none of these jargon words: stdin, json, cli,
   regex, schema, mcp. This is what keeps the job skills usable by someone who does not code.

Exit 0 when both pass, 1 otherwise. Every problem is printed.
"""

import json
import re
import sys
from pathlib import Path

# Tools the plugin exposes (plan one-plugin-plan, section 2). Deferred ones are not released yet.
KNOWN_TOOLS = {
    "list_files",
    "check_file",
    "read_file",
    "proofs_payouts",
    "proofs_gross_to_net",
    "proofs_webhooks",
    "guard_check",
    "receipts_verify",
    "watch_alerts",
    "recurring",
    "spend",
}
DEFERRED_NOTE = "Quarter Proofs 0.3.4"  # recurring and its same-day duplicate fix

# The Stripe report each Stripe-reading tool actually consumes (proofs.py HINT strings and arg help are the
# source of truth). A job skill's download steps must name the right report, so a wrong one fails CI.
STRIPE_REPORT = {
    "proofs_payouts": ["Balance summary"],
    "proofs_gross_to_net": ["Payout reconciliation"],
    "proofs_webhooks": ["event export"],
}
# The old wrong path (the Payouts list under Balances, or the Webhooks delivery list) must never appear.
BANNED_STRIPE = (
    "Payouts** tab",
    "menu **Balances**",
    "choose **Balances**",
    "Event deliveries",
)

JARGON = re.compile(r"\b(stdin|json|cli|regex|schema|mcp)\b", re.IGNORECASE)
FLAG = re.compile(r"(?:^|\s)--\w")  # a double-dash command flag, e.g. --root
SHELL_LINE = re.compile(r"^\s*[$>]\s+\S")  # a line that looks like a shell prompt
TYPED_PATH = re.compile(r"(?:\$\{|[A-Za-z]:\\|\\\\|(?:^|\s)[./~][^\s]*[/\\])")

START = "<!-- answer-template -->"
END = "<!-- /answer-template -->"


def answer_template(text):
    i = text.find(START)
    j = text.find(END)
    if i < 0 or j < 0 or j < i:
        return None
    return text[i + len(START) : j]


def reading_check(name, template):
    problems = []
    for lineno, line in enumerate(template.splitlines(), 1):
        for word in JARGON.findall(line):
            problems.append(
                f"{name}: answer line {lineno} uses the jargon word {word!r}: {line.strip()!r}"
            )
        if FLAG.search(line):
            problems.append(
                f"{name}: answer line {lineno} has a command flag: {line.strip()!r}"
            )
        if SHELL_LINE.search(line):
            problems.append(
                f"{name}: answer line {lineno} looks like a command line: {line.strip()!r}"
            )
        if TYPED_PATH.search(line):
            problems.append(
                f"{name}: answer line {lineno} has a file path to type: {line.strip()!r}"
            )
    return problems


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 -I scripts/test-job-skills.py PLUGIN_FOLDER")
    plugin = Path(sys.argv[1]).resolve()
    repo = plugin.parent.parent  # plugins/quarter -> repo root
    skills_dir = plugin / "skills"
    manifest_path = repo / "examples" / "job-skills" / "prompts.json"

    problems = []

    # Which skills are job skills: they carry an answer template.
    job_skills = {}
    for folder in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        skill = folder / "SKILL.md"
        if not skill.is_file():
            continue
        text = skill.read_text(encoding="utf-8")
        if START in text:
            job_skills[folder.name] = text

    if not job_skills:
        problems.append("no job skills found (none has an answer-template marker)")

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        cases = manifest["cases"]
    except (OSError, ValueError, KeyError) as e:
        print(f"{manifest_path}: {e}")
        print("job-skills test: failed")
        sys.exit(1)

    cased = {}
    for case in cases:
        name = case.get("skill", "?")
        cased[name] = case
        if name not in job_skills:
            problems.append(
                f"manifest names skill {name!r}, which has no SKILL.md with an answer template"
            )
            continue
        if not case.get("prompt", "").strip():
            problems.append(f"{name}: manifest case has no prompt")
        tool = case.get("tool")
        if tool not in KNOWN_TOOLS:
            problems.append(
                f"{name}: manifest tool {tool!r} is not a known Quarter tool"
            )
        body = job_skills[name]
        if tool and tool not in body:
            problems.append(
                f"{name}: SKILL.md never names the tool {tool!r} the manifest says it calls"
            )
        if case.get("deferred") and DEFERRED_NOTE not in body:
            problems.append(
                f"{name}: tool is deferred but SKILL.md does not tell the user {DEFERRED_NOTE!r}"
            )
        if tool in STRIPE_REPORT and not any(r in body for r in STRIPE_REPORT[tool]):
            problems.append(
                f"{name}: download steps name no report {tool} reads (expected one of {STRIPE_REPORT[tool]})"
            )
        ex = repo / "examples" / "job-skills" / case.get("example", "")
        if not ex.is_dir():
            problems.append(
                f"{name}: example folder {case.get('example')!r} does not exist"
            )
        else:
            for f in case.get("files", []):
                if not (ex / f).is_file():
                    problems.append(
                        f"{name}: example file {f!r} missing from {case.get('example')}"
                    )

    # Every job skill must have a case, and must pass the reading check.
    for name, body in job_skills.items():
        if name not in cased:
            problems.append(
                f"job skill {name!r} has no scripted prompt in the manifest"
            )
        for banned in BANNED_STRIPE:
            if banned in body:
                problems.append(
                    f"{name}: uses the wrong Stripe export wording {banned!r}"
                )
        template = answer_template(body)
        if template is None:
            problems.append(f"{name}: answer template markers are malformed")
            continue
        problems.extend(reading_check(name, template))

    for p in problems:
        print(p)
    print(f"job skills {len(job_skills)}, scripted prompts {len(cases)}")
    print("job-skills test: failed" if problems else "job-skills test: passed")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
