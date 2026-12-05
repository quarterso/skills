---
name: what-subscriptions-do-i-have
description: Find the recurring charges and subscriptions hiding in a personal bank or card statement, and list them in plain words with how much and how often. Use for "what subscriptions do I have", "what am I paying for every month", "find my recurring charges", or a Quarter Personal subscription review.
---

# What subscriptions do I have?

Part of **Quarter Personal**. For anyone who wants to see every subscription and recurring charge in their own bank or card statement, so nothing is being paid for and forgotten. You do not need to know any code.

## Get your file

1. Sign in to your bank or card account.
2. Open the account you pay subscriptions from.
3. Find **Statements**, **Download** or **Export**.
4. Choose the last few months (three or more makes recurring charges easy to spot) and pick **CSV** (or **OFX**/**QFX** if that is all that is offered).
5. Save it into the one folder Quarter is allowed to read, for example `statement.csv`.

## What I do

I call the Quarter Personal tool `recurring` on your folder. It reads your statement, finds the charges that come back on a regular beat, and groups them by who charged you. It reads only; it never moves money and never goes online. Every charge I list names the file and line it came from.

## If Quarter Personal is not ready yet

The `recurring` part of Quarter Personal is new and needs **Quarter Proofs 0.3.3 or later**. If your Quarter is older than that, I will not pretend to have an answer; I will tell you it needs the update and stop there, so you are never given a made-up list.

## How I list them

For each thing that comes back regularly:

- **The name** as it appears on your statement.
- **How much**, each time.
- **How often:** monthly, yearly or weekly, as best the dates show.
- **When it last charged**, and the file and line it is on.

I only call something a subscription when the charges actually repeat. A one-off payment is left off the list.

## The spreadsheet I leave you

I write a file called `subscriptions.csv` in your folder, one row per recurring charge: the name, the amount, how often, when it last charged, and the file and line. Open it in Excel, Numbers or Google Sheets, and tick off the ones to keep or cancel.

<!-- answer-template -->
The answer the person sees:

```text
(If Quarter Personal is not ready:)
Finding your subscriptions needs an update to Quarter Personal (Quarter Proofs 0.3.3 or later). I did not guess. Once it is updated, bring your statement again and I will list them.

(When it is ready, I fill in the numbers from the file:)
I found {count} recurring charges in your statement for {range}.

The regular ones are: {names}.
The largest is {top_name} at {top_amount}, charged {top_frequency}, last seen on {top_date} (statement.csv line {top_line}).
Together these come to about {monthly_total} a month.

I wrote the full list to subscriptions.csv in your folder. Tick the ones you want to keep.
```
<!-- /answer-template -->

## What this cannot do

- It does not cancel anything or move any money. It shows you what repeats; cancelling is yours to do with each company.
- It does not give financial advice, and it will not tell you which to drop.
- It reads only your folder, so it finds what is in the statement you brought and nothing outside it.

Next step: to cancel one, contact that company directly. To see whether any of these got more expensive, use the "Did any price go up?" check.
