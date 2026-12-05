# Quarter Skills

Six money skills that teach an AI coding tool to handle money correctly, plus the Quarter plugin for Claude Code. Read-only. Local only.

## Run it in 60 seconds

No download needed: the skills are plain markdown in this repository. From a clone, one command checks that the plugin is valid and that the exports for other tools match the skills:

```sh
sh examples/guard/run.sh
```

Expected output:

```
guard: ok (exports match the skills; the plugin validates)
```

That runs `export_skills.py --check` and `validate-plugin.py` on the files in this repository, so a stranger gets an answer in under a minute without bringing a file.

## The skills

Each skill is a `SKILL.md` under `plugins/quarter/skills/`. Each names its sources and what it does not cover.

| Skill | Teaches |
|---|---|
| `money-in-minor-units` | Integer minor units, currency exponents, exact parsing, rounding, splitting |
| `business-days-and-arrivals` | Fed holidays and observed dates, business days, dates against instants, payout arrival windows |
| `stripe-webhooks-idempotent` | Signature checks on the raw body, deduplicating events, ordering, retries, idempotency keys |
| `stripe-app-sync` | Subscription status to access, fulfilment from webhooks, nightly reconciliation |
| `double-entry-ledger` | Balanced, append-only entries, reversals, a schema sketch, mapping payment movements |
| `reconcile-payouts` | Payout to transactions, payout to bank deposit, deposit to books, an honest answer per payout |

The skills are not your files: they are guidance a tool reads. The repository reads no bank files and moves no money.

## Use it in your tool

- **Claude Code:** install from the marketplace (see below), or load from a clone with `claude --plugin-dir plugins/quarter`.
- **Cursor:** copy `plugins/quarter/exports/cursor/.cursor/rules/` into your project.
- **Codex and other tools that read AGENTS.md:** copy `plugins/quarter/exports/AGENTS.md`.
- **Any chat:** paste a block from `plugins/quarter/exports/prompt-pack.md`.

`python3 plugins/quarter/export_skills.py` regenerates those exports from the skills; `--check` fails when they drift.

## What it answers and what it refuses

`sh examples/guard/run.sh` (and `validate-plugin.py`) answer one of:

- **ok / passed** (exit 0): the plugin manifest is valid and the exports match the skills.
- **drifted** (exit 1): an export is out of date; run `python3 plugins/quarter/export_skills.py` to regenerate it.
- **invalid plugin** (exit 1): a problem in `plugin.json`, `.mcp.json` or a `SKILL.md`; the message names each problem.

Exit codes mean the same across the Quarter tools: 0 all clear, 1 something needs a look, 2 refused or misused.

## Limits

- These are skills (guidance), not a linter: they teach correct handling, they do not scan your code for money bugs. Code-scanning is Quarter Guard's rules, which get their own repository when they ship.
- `validate-plugin.py` checks structure (manifest fields, skill front matter, no em dashes, exports in step), not the correctness of the advice. See `scripts/validate-plugin.py` for exactly what it checks.
- The MCP server named in the plugin (`quarter-ingest`) is not built here; it lives in the ingest repository.

## Use it with the rest

- **The `quarter` command:** these skills are Quarter Guard, one of the Quarter tools (Quarter Ingest, Quarter Flows, Quarter Proofs, Quarter Receipts, Quarter Watch).
- **The MCP server:** the plugin's `.mcp.json` runs `quarter-ingest mcp`, the read-only file server from the [ingest](https://github.com/quarterso/ingest) repository. Download that binary from its releases.
- **Claude Code plugin install:**

  ```
  /plugin marketplace add quarterso/skills
  /plugin install quarter@quarter
  ```

  For Claude Desktop, the `.mcpb` bundle is built by the ingest repository's release. Free listings: MCP Registry, Smithery, Glama, PulseMCP, and awesome-mcp-servers.

## Verify a download

Release archives carry `SHA256SUMS` and build attestations:

```sh
gh attestation verify FILE --repo quarterso/skills
sha256sum -c SHA256SUMS
```

## Not done yet

- No crate or PyPI publishing; distribution is a GitHub release only.
- The MCP server listings and the Claude plugin directory submission are tracked in the family repository, not here.
- CI runs Linux jobs only while the repository is private; there are no macOS jobs because this repository has no compiled code.
- No ruff lint job yet. The monorepo linted `python/` only, so the helpers moved here (`plugins/quarter/export_skills.py`, `scripts/`) were never ruff-checked and are not clean. Reformatting them is a follow-up PR, not part of this behaviour-preserving split; the pinned ruff in `python/requirements-lint.txt` is kept ready for it.
- CodeQL is not a workflow file; it is turned on as GitHub's default setup at go-public, with the rulesets.

See the family page: [quarterso/quarter](https://github.com/quarterso/quarter).
