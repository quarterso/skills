---
name: which-files-can-quarter-read
description: List the files in a folder, say which ones Quarter can read and which it cannot, and explain in plain words why a file was not understood and how to export it again. Use for "which of my files can Quarter read", "why will my file not open", "is this the right export", or checking files before a payout check.
---

# Which of my files can Quarter read?

For anyone who has put some export files in a folder and wants to know, before going further, which ones Quarter understands and which need downloading again. You do not need to know any code.

## Get your files

Put the files you want to check into the one folder Quarter is allowed to read. These usually come from:

- **Stripe:** dashboard.stripe.com, open **Reports**, then **Balance summary**, and in the **Payouts** section **Export** as **CSV**, **Itemized**.
- **Your bank:** the account page, **Statements** or **Export**, choose **CSV** (or **OFX**/**QFX**), then **Download**.
- **PayPal, Shopify or another payment service:** their reports or activity page, then **Download** or **Export**.

You do not need to rename anything. Just save them into the folder.

## What I do

I call the Quarter tool `list_files` to see everything in your folder, and `check_file` on each one. These only look; they never change a file, move money or go online. For each file I learn whether Quarter recognises its shape and can read every line cleanly.

## How I answer for each file

- **Readable:** Quarter knows this kind of file and read every line. It is ready for a payout check or a breakdown.
- **Readable with a warning:** Quarter read it, but some lines looked odd (for example a blank row or an extra heading). I tell you which lines so you can glance at them.
- **Not understood:** Quarter does not recognise the file's shape. This usually means it was saved in the wrong form. The most common fix is to download it again and choose the plain spreadsheet form (**CSV**) instead of a PDF or a report meant for printing.
- **Empty or unreadable:** the file has nothing in it, or it is a picture or document rather than an export. Download the real export and try again.

I never guess at a file I cannot read. I tell you what it looks like and what to download instead.

## The spreadsheet I leave you

I write a file called `files-check.csv` in your folder. Open it in Excel, Numbers or Google Sheets. It lists each file, my plain answer, and a short note on what to do if it was not understood.

<!-- answer-template -->
The answer the person sees (I fill in the file names from their folder):

```text
I looked at {total} files in your folder.

{readable} are ready to use: {readable_names}.
{warned} can be read but had something odd: {warned_names}. I noted the rows that looked off in the spreadsheet.
{unreadable} could not be read: {unreadable_names}. This one looks like a printout rather than a plain spreadsheet. Go back to where you downloaded it and choose the spreadsheet form, then save it in your folder and ask me again.

I wrote the full list to files-check.csv in your folder. You can open it in a spreadsheet.
```
<!-- /answer-template -->

## What this cannot do

- It does not fix a file for you, and it does not change any file; it only tells you which ones work and what to download instead.
- It does not move money or give advice.
- It reads only the folder you chose; it cannot reach anything elsewhere on your computer or online.

Next step: download the plain spreadsheet form of any file marked "not understood", save it in the folder, and run this check again. Once everything is ready, use the "Did my payouts land?" check.
