---
description: Quarter Personal. Did any price go up? Compares recurring charges across months in a personal statement.
---

Use the `did-any-price-go-up` skill. This is Quarter Personal. The person wants to know whether any of their subscriptions or regular bills got more expensive.

If they named a folder or file in "$ARGUMENTS", use that. Otherwise ask which folder holds their statement, and if they do not have it, walk them through the download as the skill describes. A longer stretch of months compares better.

Comparing prices over time needs Quarter Proofs 0.3.4 or later. If it is not available, tell the person it needs that update and stop; do not invent a change.

When it is available, say in plain sentences which repeating charges went up, down or stayed the same, each naming the file and line, and write the `price-changes.csv` spreadsheet into their folder. Tell them where it is. Do not move money or give financial advice.
