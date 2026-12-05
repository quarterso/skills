---
description: Did my Stripe payouts land in the bank? Checks a folder of Stripe and bank exports and answers in plain words.
---

Use the `did-my-payouts-land` skill. The person wants to know whether their Stripe payouts reached the bank.

If they named a folder or files in "$ARGUMENTS", use that. Otherwise ask which folder holds their Stripe payouts file and their bank file, and if they do not have them yet, walk them through downloading each one exactly as the skill describes.

Then run the payout check, answer in plain sentences with every figure naming the file and line it came from, and write the `payouts-check.csv` spreadsheet into their folder. Tell them where it is. Do not move money or give financial advice.
