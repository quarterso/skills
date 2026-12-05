---
name: did-my-payouts-land
description: Check whether every Stripe payout reached the bank, and say plainly which landed, which are late, which are short, which are missing, and which cannot be proved yet. Use for "did my payouts land", "did all my Stripe money arrive", a month-end payout check, or matching a bank statement to Stripe payouts.
---

# Did my payouts land?

For a business owner who takes card payments through Stripe and wants to know the money reached the bank. You do not need to know any code. You bring two files; I read them and answer in plain words.

## Get your two files

You need the Stripe payouts file and your bank file, both saved into the one folder Quarter is allowed to read.

**Stripe payouts file**

1. Sign in at dashboard.stripe.com.
2. Open **Reports**, then **Balance summary**.
3. Choose the month you care about at the top.
4. In the **Payouts** section click **Export**, choose **CSV**, then **Itemized**, and **Download**.
5. Save the file into your Quarter folder. A name like `stripe-payouts.csv` is fine. This file has one row per payout, with its id, its expected arrival date and its status, which is what the check needs.

**Bank file**

1. Sign in to your business bank.
2. Open the account the Stripe money arrives in.
3. Find **Statements**, **Download** or **Export**.
4. Choose the same month and pick **CSV** (or **OFX**/**QFX** if CSV is not offered).
5. Save it into the same Quarter folder, for example `bank.csv`.

## What I do

I call the Quarter tool `proofs_payouts` on your folder. It reads the two files, matches each payout to the bank credit it became, and never changes anything, never moves money and never goes online. If a figure is wrong in the file, the answer is wrong the same way, so I always tell you which file and which line a number came from.

## How I read each payout for you

- **Landed:** the bank shows the matching money on or before the day Stripe expected it.
- **Late:** the money arrived, but after the expected day. I say how many working days late.
- **Short or over:** the bank shows this payout but the amount is not the same. I give both amounts.
- **Missing:** the bank file covers the whole wait and no matching money is there.
- **Not proved yet:** your bank file stops before the wait is over, or two payouts are the same size on the same day so I cannot tell them apart. This is not a problem with your money; I just cannot prove it from these files. Download a bank file that runs a few days longer and ask again.
- **Failed or returned:** Stripe marked the payout failed or sent it back, so no bank money is expected.

## The spreadsheet I leave you

I write a file called `payouts-check.csv` in your Quarter folder. Open it in Excel, Numbers or Google Sheets. It has one row per payout: the date, the amount, my plain answer, and the file and line each number came from. You can sort it, filter it, or send it to your bookkeeper.

<!-- answer-template -->
The answer the person sees (I fill in the numbers from their files):

```text
I checked {total} payouts for {month}.

{landed} landed on time.
{late} landed late. The longest was {days} working days late ({late_amount} on {late_date}, from stripe-payouts.csv line {late_line}).
{missing} is missing: {missing_amount} that Stripe sent on {missing_date} (stripe-payouts.csv line {missing_line}) has no matching money in bank.csv, and your bank file covers the whole wait.
{short} is short: Stripe sent {short_sent} but the bank shows {short_got} (bank.csv line {short_line}).
{unproved} I cannot prove yet, because your bank file stops on {cutoff_date}, before the wait was over. Download a bank file that runs to {needed_date} and ask me again.

I wrote the full list to payouts-check.csv in your folder. You can open it in a spreadsheet.
```
<!-- /answer-template -->

## What this cannot do

- It does not move, send or recover any money. If a payout is missing, I tell you; you take it up with Stripe or your bank.
- It does not give financial or tax advice.
- It reads only the files in your folder, so the answer is only as complete as the files you brought. When in doubt it says "not proved yet" rather than guessing.

Next step: if something is missing or short, bring it to Stripe support with the date and amount from `payouts-check.csv`. If something is only "not proved yet", download a longer bank file and run the check again.
