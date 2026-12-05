---
name: what-is-in-this-payout
description: Explain what makes up one Stripe payout, from the sales inside it down to the amount that hit the bank, in plain words. Use for "what is in this payout", "why is my payout smaller than my sales", gross to net, Stripe fees, refunds, or breaking a payout into its parts.
---

# What is in this payout?

For a business owner who sees a Stripe payout and wants to know why it is the size it is: which sales went in, what Stripe took out, and what landed. You do not need to know any code. You bring one file; I read it and explain it.

## Get your file

You need the Stripe payout breakdown for the month, saved into the one folder Quarter is allowed to read.

1. Sign in at dashboard.stripe.com.
2. Open **Reports**, then **Payout reconciliation**. (Your account must have **Automatic payouts** turned on for this report to be available.)
3. Choose dates that include when the payout **left your Stripe balance**, not when it reached the bank. If you are not sure, go a few days wider.
4. In the **Payout reconciliation** section click **Download**, choose **CSV**, then **Itemized**. This version lists every sale, fee and refund inside each payout.
5. Save it into your Quarter folder, for example `stripe-payouts.csv`.

If you want to look at one single payout, open it in Stripe first, copy its id (it starts with `po_`), and tell me which one you mean.

## What I do

I call the Quarter tool `proofs_gross_to_net` on your folder. It reads the breakdown file and adds up, for each payout, the sales, the refunds, the fees and any adjustments, so the parts add back exactly to the amount that was paid out. It changes nothing, moves no money and goes nowhere online. Every number I give you names the file and line it came from.

## How I explain it

For each payout I walk from the top down:

- **Sales in this payout:** the money from the charges that settled into it.
- **Refunds:** money you gave back, taken out again here.
- **Stripe fees:** what Stripe charged to process the payments.
- **Other adjustments:** disputes, reversals or corrections, named one by one.
- **What landed:** sales, less refunds, less fees, less adjustments. This is the amount that reached the bank.

If the parts do not add back to the payout amount, I say so plainly and point at the line that does not fit, rather than hide it.

## The spreadsheet I leave you

I write a file called `payout-breakdown.csv` in your Quarter folder. Open it in Excel, Numbers or Google Sheets. It has one row for each part of the payout: sales, refunds, fees, adjustments and the final landed amount, each with the file and line it came from. You can hand it straight to your bookkeeper.

<!-- answer-template -->
The answer the person sees (I fill in the numbers from their file):

```text
Here is what makes up the payout of {net} that landed on {date}.

Sales in it: {gross} (from stripe-payouts.csv).
Refunds you gave back: {refunds}.
Stripe fees: {fees}.
Other adjustments: {adjustments}.

Start with {gross} in sales, take off {refunds} in refunds, {fees} in fees and {adjustments} in adjustments, and you are left with {net}. That is the amount that reached your bank.

I wrote every line to payout-breakdown.csv in your folder. You can open it in a spreadsheet.
```
<!-- /answer-template -->

## What this cannot do

- It does not move or change any money; it only explains a payout that already happened.
- It does not give financial or tax advice, and it does not tell you whether a fee is right to charge; it only shows you what was charged.
- It reads only your file, so it covers the payouts in that file and no others.

Next step: to see whether each payout actually reached the bank, use the "Did my payouts land?" check with your bank file as well.
