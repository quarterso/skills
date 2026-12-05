# Install Quarter (for everyone)

Quarter reads your bank and payment files and answers money questions in plain words. It reads only; it never moves money and never goes online. You bring the files; Quarter stays on your computer.

There are two ways to install it. Pick the one that matches how you use Claude.

## If you use the Claude app (most people)

This is the one-click way. No code, no terminal.

1. Download the Quarter extension file. It ends in `.mcpb` and is on the Quarter releases page (github.com/quarterso/skills/releases).
2. Open the Claude app.
3. Open **Settings**, then **Extensions**.
4. Drag the `.mcpb` file onto the window, or click **Install extension** and choose the file.
5. When it asks for your **files folder**, choose one folder on your computer where you will keep the files you want Quarter to read. Quarter will read only that folder.
6. That is it. Start a chat and ask, for example, "Did my payouts land this month?"

To add the job skills (the plain-language helpers like "What is in this payout?"):

1. Download the skills zip from the same releases page (`quarter-skills.zip`).
2. In the Claude app open **Settings**, then **Capabilities** (or **Skills**).
3. Choose **Add skills** and pick the zip.
4. The skills now show up when you ask a money question in plain words.

## If you are a developer using Claude Code

Install from the marketplace in a Claude Code session:

```
/plugin marketplace add quarterso/skills
/plugin install quarter@quarter
```

Or, from a clone of this repository:

```sh
claude --plugin-dir plugins/quarter
```

You will be asked for your files folder and, if you built it yourself, the Quarter command. The slash commands (`/quarter:payouts`, `/quarter:gross-to-net`, `/quarter:webhooks`, `/quarter:guard`, `/quarter:check`, and the Quarter Personal ones `/quarter:personal-subscriptions`, `/quarter:personal-spending`, `/quarter:personal-prices`) are ready once it is installed.

## What you can ask

- Did my payouts land this month?
- What is in this payout?
- Which of my files can Quarter read?
- Set up an alert for a missing payout.
- Did my app miss any Stripe webhooks? (for developers)
- Review the money code in this change. (for developers)

Quarter Personal, for your own money:

- What subscriptions do I have?
- Where did my money go this month?
- Did any price go up?

The Quarter Personal answers need Quarter Proofs 0.3.3 or later. If your Quarter is older, it will tell you it needs the update rather than guess.

## What Quarter will not do

It never moves, sends or recovers money, and it never gives financial or tax advice. It reads the files in your folder and tells you what they say, naming the file and line behind every number.
