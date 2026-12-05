---
description: Which of my files can Quarter read? Lists a folder and says which exports are ready and which need downloading again.
---

Use the `which-files-can-quarter-read` skill. The person wants to know which files in their folder Quarter understands and which need downloading again.

If they named a folder in "$ARGUMENTS", use that. Otherwise ask which folder holds the files they want checked.

Then list the folder, say in plain words which files are ready, which have something odd, and which were not understood (and what to download instead), and write the `files-check.csv` spreadsheet into their folder. Tell them where it is. Do not change any file, move money, or give financial advice.
