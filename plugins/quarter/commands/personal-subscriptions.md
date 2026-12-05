---
description: Quarter Personal. What subscriptions do I have? Finds the recurring charges in a personal bank or card statement.
---

Use the `what-subscriptions-do-i-have` skill. This is Quarter Personal. The person wants to see the subscriptions and recurring charges in their own bank or card statement.

If they named a folder or file in "$ARGUMENTS", use that. Otherwise ask which folder holds their statement, and if they do not have it, walk them through the download as the skill describes.

The `recurring` part of Quarter Personal needs Quarter Proofs 0.3.4 or later. If it is not available, tell the person it needs that update and stop; do not invent a list.

When it is available, list the recurring charges in plain sentences, each naming the file and line, and write the `subscriptions.csv` spreadsheet into their folder. Tell them where it is. Do not cancel anything, move money, or give financial advice.
