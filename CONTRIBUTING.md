# Contributing

Thanks for helping. Questions, ideas and "how do I" belong in [Discussions](https://github.com/quarterso/quarter/discussions).
Bugs and concrete feature requests are issues. Issues labelled **good first issue** are small, well scoped and a
good way in. Everyone here follows the [code of conduct](CODE_OF_CONDUCT.md).

Never attach a real bank file, account number or customer name to an issue or pull request. Describe the case instead.

## Build and test

This repository is markdown skills plus two Python helpers. You need `python3` (3.9 or later, standard library only).
Run all of these before you send a change. CI runs the same ones.

```sh
python3 -I scripts/validate-plugin.py plugins/quarter
python3 -I scripts/release-check.py
sh examples/guard/run.sh
```

If you change a skill, regenerate the exports so they stay in step:

```sh
python3 plugins/quarter/export_skills.py
```

The lint job uses ruff, pinned by version and hash in `python/requirements-lint.txt`:

```sh
python3 -m pip install --require-hashes --only-binary :all: --no-deps -r python/requirements-lint.txt
ruff check plugins/quarter/export_skills.py scripts/
ruff format --check plugins/quarter/export_skills.py scripts/
```

## Code rules

- Smallest correct change, in the style of the file you are in.
- The Python helpers keep to the standard library.
- No em dash anywhere; `validate-plugin.py` fails on one in the plugin folder.
- Comments are one line and say why, not what.
- A user-visible change adds a line to CHANGELOG.md, written so someone could share it.
- Plain, short sentences in docs and messages. An error says what was wrong and what to do instead.

## Sign-off

This project uses the Developer Certificate of Origin (https://developercertificate.org) and has no contributor license agreement. Sign off every commit:

```sh
git commit -s
```

That adds a `Signed-off-by` line with your name and email address. By adding it you state that you wrote the change or have the right to submit it under the Apache License 2.0.

## Security problems

Do not open a public issue. See `SECURITY.md`.
