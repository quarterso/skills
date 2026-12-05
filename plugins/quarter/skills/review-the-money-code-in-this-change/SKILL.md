---
name: review-the-money-code-in-this-change
description: Review a code change for money-handling mistakes (float money, unsigned or non-idempotent webhooks, naive date and business-day maths, unbalanced ledgers, bad payout reconciliation) and report each with the file and line. Use for "review the money code in this change", "check this diff for money bugs", or a money-aware code review before merge.
---

# Review the money code in this change

For a developer who wants the money-handling parts of a change checked before it merges: amounts kept as floats, webhooks without a signature check or not safe to run twice, date maths that ignores business days, ledgers that do not balance, and payout matching that trusts an amount alone.

## Get the change in front of Quarter

Put the code Quarter should read into the one folder it is allowed to read.

1. From your repository, save the changed files, or the diff, into that folder. Either the files themselves or a saved diff works.
2. If you want only the change reviewed, export the diff: in your terminal `git diff main > change.diff` (or your host's **Download patch** on the pull request), and save it in the folder.
3. Keep it to the money-touching code; Quarter reads whatever is in the folder.

## What I do

I call the Quarter tool `guard_check` on your folder. It reads the code and flags the money mistakes it recognises, each tied to the file and line. It reads only; it changes no code, moves no money and goes nowhere online. For anything it flags, I show you the file and line and explain what is wrong in plain terms, and I point you at the matching Quarter Guard money skill for how to do it right.

## What it looks for, and the skill that fixes each

- **Money kept as a float** (a price or balance in a decimal number): see `money-in-minor-units`.
- **A webhook handler with no signature check, or one not safe to run twice:** see `stripe-webhooks-idempotent`.
- **Date maths that counts calendar days where it should count business days,** or mixes a date with an instant: see `business-days-and-arrivals`.
- **A ledger whose entries do not balance, or that is edited in place instead of reversed:** see `double-entry-ledger`.
- **Payout matching that trusts an amount alone,** or treats "not proved" as "arrived": see `reconcile-payouts`.

## The spreadsheet I leave you

I write a file called `money-review.csv` in your folder, one row per finding: the file, the line, what is wrong in a sentence, and which money skill explains the fix. Open it in a spreadsheet or paste it into the pull request.

<!-- answer-template -->
The answer the person sees (I fill in the findings from their code):

```text
I reviewed the money-handling code in this change and found {total} things to look at.

{floats} place keeps money as a decimal number, which loses cents over time: {float_file} line {float_line}. Keep amounts as whole cents instead.
{hooks} webhook handler is not safe to run twice, so a repeat delivery could charge or ship twice: {hook_file} line {hook_line}.
{dates} date calculation counts every day instead of only working days, so an arrival date will be wrong: {date_file} line {date_line}.

Each finding points to the matching Quarter Guard money skill for how to do it right. Nothing in your code was changed.

I wrote every finding to money-review.csv in your folder.
```
<!-- /answer-template -->

## What this cannot do

- It does not change your code or fix anything; it reports and points at the right skill.
- It does not move money or give financial advice.
- It flags the mistakes it recognises; a clean result means it found none of those, not that the code is proved correct. It reads only the folder you gave it.

Next step: fix each finding using the money skill it names, then run the review again to confirm the findings are gone.
