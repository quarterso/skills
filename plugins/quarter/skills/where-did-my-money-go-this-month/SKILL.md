---
name: where-did-my-money-go-this-month
description: Sort a personal bank or card statement into plain spending groups and show where the money went this month, biggest first. Use for "where did my money go this month", "break down my spending", "what did I spend on", or a Quarter Personal spending review.
---

# Where did my money go this month?

Part of **Quarter Personal**. For anyone who wants a plain picture of their own spending for the month, grouped so the big areas stand out. You do not need to know any code.

## Get your file

1. Sign in to your bank or card account.
2. Open the account you spend from.
3. Find **Statements**, **Download** or **Export**.
4. Choose this month and pick **CSV** (or **OFX**/**QFX** if that is all that is offered).
5. Save it into the one folder Quarter is allowed to read, for example `statement.csv`.

## What I do

I call the Quarter Personal tool `recurring` to pull out the charges that repeat, and (when it is available) the `spend` tool to group the rest, over your folder. They read only; they never move money and never go online. Every total I give names the lines it is built from, so you can trace any group back to the statement.

## If Quarter Personal is not ready yet

The grouping part of Quarter Personal is new and needs **Quarter Proofs 0.3.3 or later**. If your Quarter is older, I will tell you it needs the update rather than show a made-up breakdown.

## How I group it

- I put each payment into a plain group: shopping, food, travel, bills, subscriptions, and so on.
- I add up each group and show them biggest first, so the areas taking the most are at the top.
- Money coming in (pay, refunds) is kept separate from money going out, so the groups are spending only.
- Anything I am unsure how to group goes in an "other" group rather than being forced somewhere wrong.

## The spreadsheet I leave you

I write a file called `spending.csv` in your folder, one row per group with its total and share of the month, and the lines behind it. Open it in Excel, Numbers or Google Sheets.

<!-- answer-template -->
The answer the person sees:

```text
(If Quarter Personal is not ready:)
Grouping your spending needs an update to Quarter Personal (Quarter Proofs 0.3.3 or later). I did not guess. Once it is updated, bring your statement again.

(When it is ready, I fill in the numbers from the file:)
Here is where your money went in {month}. You spent {total_out} in all.

Biggest first:
{group_1}: {amount_1}.
{group_2}: {amount_2}.
{group_3}: {amount_3}.
The rest came to {amount_rest}.

Your single largest payment was {top_amount} to {top_name} on {top_date} (statement.csv line {top_line}).

I wrote the full breakdown to spending.csv in your folder.
```
<!-- /answer-template -->

## What this cannot do

- It does not move money, pay anything or set a budget. It shows you where the money went.
- It does not give financial advice.
- It reads only the statement in your folder, so it covers that account and that month, nothing else.

Next step: to see what you pay on a repeat, use "What subscriptions do I have?". To catch rises, use "Did any price go up?".
