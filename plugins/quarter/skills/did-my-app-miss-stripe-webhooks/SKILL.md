---
name: did-my-app-miss-stripe-webhooks
description: Check whether an app missed or double-processed Stripe webhook events, by comparing the events Stripe sent against what the app recorded, and say plainly which were missed, which were handled twice, and which cannot be proved yet. Use for "did my app miss Stripe webhooks", missed events, duplicate processing, or webhook reconciliation.
---

# Did my app miss Stripe webhooks?

For a developer who wants to know whether their application received and handled every Stripe webhook event, or whether some were dropped or processed twice. You bring two files; the check reads them and answers.

## Get your two files

Save both into the one folder Quarter is allowed to read.

**What Stripe sent** (the check reads this as a JSON-lines event export, one event per line)

1. List the events Stripe recorded for the range from the Events API, for example with the Stripe CLI: `stripe events list --created-gte <start> --created-lte <end>`, or page the `/v1/events` API.
2. Save them one event per line (JSON lines) into your Quarter folder, for example `stripe-events.jsonl`. The Workbench **Events** view can also export events; save the export as JSON lines.

**What your app recorded** (a CSV log with `event_id` and `processed_at`)

1. Export the events your app stored when it handled them: the event id and the time it processed each one.
2. Save a CSV with the columns `event_id` and `processed_at`, one row per event your app recorded, for example `app-events.csv`.

## What I do

I call the Quarter tool `proofs_webhooks` on your folder. It lines up what Stripe sent against what your app recorded, by event id, and tells you where the two disagree. It reads only, changes nothing, moves no money and goes nowhere online. Every event I name carries the file and line it came from.

## How I read each event

- **Handled once:** Stripe sent it and your app recorded it exactly once. This is the healthy case.
- **Missed:** Stripe sent it and your app has no record of it. These are the ones that can leave an order unfulfilled or a subscription out of step.
- **Handled more than once:** your app recorded the same event id more than once. If your handler is not safe to run twice, these can double-ship or double-charge.
- **Recorded but not in the Stripe file:** your app has an event the Stripe file does not cover, usually because the two files span different times. I say so rather than call it an error.
- **Not proved yet:** the two files do not cover the same time range, so I cannot judge the events at the edges. Export both files for the same range and ask again.

## The spreadsheet I leave you

I write a file called `webhooks-check.csv` in your folder, with one row per event: its id, its type, when Stripe sent it, when your app recorded it, my plain answer, and the file and line each came from. Open it in a spreadsheet, or feed it back into your own tooling.

<!-- answer-template -->
The answer the person sees (I fill in the numbers from their files):

```text
I compared {total} events for {range}.

{handled} were handled once, which is healthy.
{missed} were missed: your app never recorded them. The first was event {missed_id} that Stripe sent on {missed_date} (stripe-events.jsonl line {missed_line}).
{dup} were handled more than once: event {dup_id} was recorded {dup_count} times (app-events.csv lines {dup_lines}). If your handler is not safe to run twice, check what it did each time.
{unproved} I cannot judge yet, because the two files do not cover the same stretch of time. Export both for the same range and ask me again.

I wrote the full list to webhooks-check.csv in your folder.
```
<!-- /answer-template -->

## What this cannot do

- It does not replay, resend or fix any event. It tells you which were missed or doubled; repairing the effect is your code's job.
- It does not move money or give advice.
- It judges only the events both files cover, and says "not proved yet" at the edges rather than guessing.

Next step: for a missed event, resend it from Stripe (Developers, Webhooks, the event, Resend) or backfill from your own records. To stop events being handled twice, see the `stripe-webhooks-idempotent` money skill, and run this check again after.
