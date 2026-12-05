---
description: What is in this Stripe payout? Breaks a payout down from sales to fees to the amount that landed, in plain words.
---

Use the `what-is-in-this-payout` skill. The person wants to understand what makes up a Stripe payout: the sales in it, the refunds, the fees, and what reached the bank.

If they named a folder, file or payout id in "$ARGUMENTS", use that. Otherwise ask which folder holds their Stripe payout breakdown file, and if they do not have it, walk them through the download exactly as the skill describes.

Then break the payout down, answer in plain sentences with every figure naming the file and line, and write the `payout-breakdown.csv` spreadsheet into their folder. Tell them where it is. Do not move money or give financial advice.
