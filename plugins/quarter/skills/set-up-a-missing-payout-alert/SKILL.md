---
name: set-up-a-missing-payout-alert
description: Set up a Quarter Watch alert that tells you when a Stripe payout is late or missing, and explain in plain words what it will watch for and what it will not do. Use for "set up an alert for a missing payout", "tell me when money does not arrive", "watch my payouts", or turning the payout check into something that runs on its own.
---

# Set up an alert for a missing payout

For a business owner who does not want to run the payout check by hand every month and would rather be told when a payout is late or has not arrived. You do not need to know any code.

## What you need first

The alert watches the same two kinds of files the payout check reads, so you set up the folder once:

- A folder Quarter is allowed to read, with your latest **Stripe payouts** file and **bank** file in it.
- To download them, follow the steps in the "Did my payouts land?" skill (Stripe: **Reports**, **Balance summary**, the **Payouts** section, **Export**, **CSV**, **Itemized**; bank: **Statements** or **Export**, choose **CSV**).
- Keep saving the newest files into that same folder, so the alert always has fresh data to look at.

## What I do

I set up Quarter Watch to run the payout check for you on a schedule and call the Quarter tool `watch_alerts` to show what is currently firing. Watch only reads your folder; it never moves money, never goes online and never changes a file. I will tell you, in plain words, exactly what it will watch for before anything is switched on, and leave the switch-on to you.

## How the alert reads your payouts

Watch uses the same plain answers as the payout check:

- **Late:** a payout arrived, but after the day Stripe expected it. The alert can tell you as soon as a payout passes its expected day with nothing in the bank yet.
- **Missing:** the wait is over and the money is not in your bank file. This is the one most worth an alert.
- **Short:** the money arrived but the amount does not match.
- **Not proved yet:** the bank file does not yet cover the whole wait. The alert will not cry wolf here; it waits for a longer bank file before deciding.

You choose which of these you want to hear about. Most people want "missing" and "late".

## The note I leave you

I write a file called `alert-setup.csv` in your folder that records what the alert watches for, which folder it reads, and how often it runs, so you have a plain record of what you turned on. Open it in Excel, Numbers or Google Sheets.

<!-- answer-template -->
The answer the person sees (I fill in their choices):

```text
Here is the alert I can set up for you.

What it watches: your Stripe payouts against your bank file, in your Quarter folder.
It will tell you when a payout is {chosen_states}.
How often it looks: {frequency}.
It will not warn you while a payout is only "not proved yet", so you will not get a false alarm before your bank file catches up.

This only watches and tells you. It never moves money and never fixes a late payout; it just lets you know early so you can ask Stripe or your bank.

I wrote what the alert watches to alert-setup.csv in your folder. To turn it on, say the word and I will switch it on; turning it on is your call.
```
<!-- /answer-template -->

## What this cannot do

- It does not move, send or recover money. It tells you a payout is late or missing; acting on it is up to you.
- It does not give financial or tax advice.
- It only sees the files you keep in the folder, so it is only as fresh as the files you save there. If you stop adding new files, the alert has nothing new to check.

Next step: keep saving your newest Stripe and bank files into the folder. When an alert fires, open `payouts-check.csv` from the "Did my payouts land?" check for the date and amount, and take that to Stripe or your bank.
