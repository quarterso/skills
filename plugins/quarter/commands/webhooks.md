---
description: Did my app miss any Stripe webhook events? Compares what Stripe sent against what the app recorded.
---

Use the `did-my-app-miss-stripe-webhooks` skill. The developer wants to know whether their app missed or double-processed Stripe webhook events.

If they named a folder or files in "$ARGUMENTS", use that. Otherwise ask which folder holds the Stripe event export and their app's own event record, and if they do not have them, walk them through exporting each one as the skill describes.

Then compare the two, answer in plain sentences with every event naming the file and line, and write the `webhooks-check.csv` spreadsheet into their folder. Tell them where it is. Do not move money or give financial advice.
