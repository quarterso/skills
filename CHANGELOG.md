# Changelog

Changes to the Quarter plugin and its money skills are listed here, following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions follow semantic versioning. While the version is below 1.0.0, a minor version may change the public shape.

## Unreleased

- **The plugin has the Quarter logo and says what it does today.** `plugin.json` gains `icon` (`./logo.png`, the
  512 px Quarter mark; Anthropic's plugin directory shows it, Claude Code does not read it), version 0.3.2, and the
  description of the 14-tool `quarter mcp` it runs, the same words as the quarter repository's plugin. The marketplace
  entry now carries that description too (it still said "Quarter Ingest over MCP"). `scripts/validate-plugin.py` fails
  when the entry's description differs from `plugin.json`, when an entry carries `icon`, or when the icon is not a
  512 x 512 PNG in the plugin.
- Split out of the `quarter` monorepo into its own repository. No change to the skills or the plugin.

## Before the split

The skills and the plugin were developed in the `quarter` monorepo. For their history up to the split, see [quarter's CHANGELOG](https://github.com/quarterso/quarter/blob/main/CHANGELOG.md).
