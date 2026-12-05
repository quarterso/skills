---
description: Review the money-handling code in a change for common mistakes (float money, unsafe webhooks, bad date maths, unbalanced ledgers).
---

Use the `review-the-money-code-in-this-change` skill. The developer wants the money-handling parts of a change checked before merge.

If they named a folder, files or a diff in "$ARGUMENTS", use that. Otherwise ask them to put the changed files or a saved diff into the folder Quarter can read, as the skill describes.

Then review the money code, report each finding with its file and line in plain terms, point each one at the matching Quarter Guard money skill, and write the `money-review.csv` spreadsheet into their folder. Tell them where it is. Change no code, move no money, give no financial advice.
