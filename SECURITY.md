# Security policy

No independent security review of this code has been done.

## Reporting a problem

Send an email to hello@quarterfi.com with the word Security in the subject. Please do not open a public issue for a problem that could put someone at risk.

Say what you found, the commit you tested, and the smallest input or steps that show it. A failing check is the most useful report.

There is no bug bounty. We do not promise a response time.

## In scope

- The plugin or a skill telling a tool to do something unsafe with money or secrets.
- `validate-plugin.py` or `export_skills.py` passing a plugin or exports that are in fact broken or out of step.
- An export (Cursor rule, AGENTS.md, prompt pack) that does not match the skill it was generated from.

## Out of scope

- The advice in a skill being incomplete. Each skill states what it does not cover; open an issue for that.
- Problems in dependencies. This repository has none at runtime; the only dev tool is ruff, pinned by hash.

## Supported versions

Only the latest commit on the main branch. There is no released version yet.
