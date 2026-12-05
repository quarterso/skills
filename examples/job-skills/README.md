# Job skill examples

Small, synthetic example files for the Quarter job skills, plus `prompts.json`, a scripted prompt per skill.

The numbers here are made up. They are shaped so each skill has something real to say:

- `payouts/` and the alert: four Stripe payouts; one (`po_0002`) lands a day late, one (`po_0003`) is missing from the bank file.
- `gross-to-net/`: one payout broken into sales, a refund, a fee and an adjustment that add back to the net.
- `files/`: one readable CSV and one file saved in the wrong form, so the file check has both to report.
- `webhooks/`: Stripe sent four events; the app missed one (`evt_0003`) and handled one twice (`evt_0002`).
- `review/`: a short code file with a float-money mistake and an unsafe webhook handler.
- `personal/`: a few months of a personal statement with two subscriptions, one of which goes up in price.

Run the job-skills test (reading check plus manifest check) from the repository root:

```sh
python3 -I scripts/test-job-skills.py plugins/quarter
```
