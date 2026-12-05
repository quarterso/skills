---
name: did-any-price-go-up
description: Compare recurring charges across months in a personal bank or card statement and say in plain words which subscriptions or regular bills got more expensive, by how much and when. Use for "did any price go up", "which subscriptions raised their prices", "am I paying more than I used to", or a Quarter Personal price-rise check.
---

# Did any price go up?

Part of **Quarter Personal**. For anyone who wants to know whether their subscriptions or regular bills quietly got more expensive. You do not need to know any code.

## Get your file

1. Sign in to your bank or card account.
2. Open the account your subscriptions are charged to.
3. Find **Statements**, **Download** or **Export**.
4. Choose a long enough stretch to compare, ideally six months or more, and pick **CSV** (or **OFX**/**QFX** if that is all that is offered).
5. Save it into the one folder Quarter is allowed to read, for example `statement.csv`.

## What I do

I call the Quarter Personal tool `recurring` on your folder. It finds the charges that repeat and lines up what each one cost over time, so a rise stands out. It reads only; it never moves money and never goes online. Every price I name carries the file and line it came from.

## If Quarter Personal is not ready yet

Comparing prices over time needs **Quarter Proofs 0.3.4 or later**. If your Quarter is older, I will tell you it needs the update rather than invent a change.

## How I read it

For each repeating charge:

- **Went up:** the amount is higher than it was. I give the old price, the new price, and the month it changed.
- **Went down:** the amount dropped. I say so too.
- **Steady:** same amount throughout, no change.
- **Not enough to tell:** it only appears once or twice, so there is nothing to compare yet. I say that rather than call it steady.

## The spreadsheet I leave you

I write a file called `price-changes.csv` in your folder, one row per repeating charge: its name, the old price, the new price, the month it changed, and the file and line. Open it in Excel, Numbers or Google Sheets.

<!-- answer-template -->
The answer the person sees:

```text
(If Quarter Personal is not ready:)
Comparing prices over time needs an update to Quarter Personal (Quarter Proofs 0.3.4 or later). I did not guess. Once it is updated, bring a few months of statements and I will compare them.

(When it is ready, I fill in the numbers from the file:)
I compared your repeating charges across {range}.

{up} went up. The biggest rise was {top_name}, from {old_amount} to {new_amount} starting {change_month} (statement.csv line {change_line}).
{down} went down.
{steady} stayed the same.
{thin} I could not judge, because they only show once or twice in this file.

I wrote the full list to price-changes.csv in your folder.
```
<!-- /answer-template -->

## What this cannot do

- It does not change, cancel or move any money. It shows you what went up; what to do about it is yours.
- It does not give financial advice.
- It reads only your statement, so it can only compare what is in the file. The longer the stretch you bring, the more it can tell.

Next step: for a rise you did not expect, contact that company. To see the full list of what repeats, use "What subscriptions do I have?".
