# Quarter plugin

Finance tools for AI coders. Version 0.3.1, pre-release. Everything here reads; nothing moves money. Nothing leaves your machine.

| Inside | What it is | Status |
|---|---|---|
| **Quarter Ingest** (MCP server `quarter-ingest`) | Read, check and clean bank and payment export files: OFX, QFX, BAI2, camt.053, NACHA, bank CSV, Stripe, PayPal, Shopify, Adyen, Amazon. Each record cites its source line. | Works. The binary lives in the ingest repository. |
| **The money skills** | Six skills that teach an AI coder to handle money correctly. | Works. Plain markdown, each skill citing its sources. |
| **Quarter Data MCP** | Public US bank, enforcement, Treasury and stablecoin data, each answer with its source. | Coming. Not in this plugin yet. |

## The money skills

| Skill | Teaches |
|---|---|
| `money-in-minor-units` | Integer minor units, currency exponents, exact parsing, rounding, splitting |
| `business-days-and-arrivals` | Fed holidays and observed dates, business days, dates against instants, payout arrival windows |
| `stripe-webhooks-idempotent` | Signature checks on the raw body, deduplicating events, ordering, retries, idempotency keys |
| `stripe-app-sync` | Subscription status to access, fulfilment from webhooks, nightly reconciliation |
| `double-entry-ledger` | Balanced, append-only entries, reversals, a schema sketch, mapping payment movements |
| `reconcile-payouts` | Payout to transactions, payout to bank deposit, deposit to books, an honest answer per payout |

Each skill names its sources and what it does not cover.

## Use it in Claude Code

Install it from this repository's marketplace, in a Claude Code session:

```
/plugin marketplace add quarterso/skills
/plugin install quarter@quarter
```

Quarter Ingest is the `quarter-ingest` binary from the ingest repository's release archive for your system (github.com/quarterso/ingest/releases). From a clone of this repository you can load the plugin from its folder:

```sh
claude --plugin-dir plugins/quarter
```

The plugin asks for three settings:

| Setting | What to give |
|---|---|
| `root` | The one folder Quarter may read. Nothing outside it is opened, and nothing in it is written. |
| `quarter_bin` | The `quarter` command (default `quarter` on PATH) |
| `engines_dir` | The folder of pinned, verified engines that `scripts/fetch-engines.py` in the quarter repository fills once |

Check it with `claude plugin validate plugins/quarter`, then run `/mcp` in a session to see the server.

## Use it in other clients

**The skills everywhere.** `python3 export_skills.py` writes Cursor rules (`exports/cursor/.cursor/rules/*.mdc`), an
`exports/AGENTS.md` for clients that read one, and `exports/prompt-pack.md` to paste into any chat.
`--check` fails when the copies drift from the skills.

**Quarter Ingest in any MCP client.** The server runs over stdio:

```json
{"mcpServers": {"quarter-ingest": {"command": "quarter-ingest", "args": ["mcp", "--root", "/path/to/exports"]}}}
```

That is the shape Cursor (`.cursor/mcp.json`) and Claude Desktop use. VS Code (`.vscode/mcp.json`) names the key
`servers` and needs `"type": "stdio"` on the server.

## Names

The tools run under one `quarter` command: Quarter Ingest (`quarter ingest`, these file readers), Quarter Flows (`quarter flows`), Quarter Proofs (`quarter proofs`), Quarter Receipts (`quarter receipts`). Quarter Guard, which checks code for the same money mistakes these skills teach, is its own tool: https://github.com/quarterso/guard. Quarter Watch (monitoring) and Quarter Data (public data over MCP) are not in this repository yet.
