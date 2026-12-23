# Aggio Labs

Instructions for any AI model or coding agent working in this repository (Claude
Code, Codex, Cursor, Copilot, Gemini...).

This repository holds what every repository of Aggio Labs shares: the
conventions, the settings of the linters that apply them, the shared workflows,
the rulesets, the brand kit and the profile of the organization. Its map is at
the end of the README.

## Read the conventions first

- The file of `conventions` that covers what you change: [Git](conventions/Git.md)
  and [Markdown](conventions/Markdown.md) for every change here,
  [Files](conventions/Files.md) for a setting, [New
  Repository](conventions/NewRepository.md) for what a repository starts with.
- A convention and its settings change together, in the same pull request: the
  rule in `conventions`, its setting in `.github/linters` (or at the root for
  `.editorconfig`, `.gitattributes`, `.markdownlint.jsonc` and `.gdlintrc`), with
  the reason for the rule. Each repository then copies the settings again.
- The logos and banners are drawn by `assets/brand/produits/build.py`, never
  edited by hand.

## Checks to run

- `npx markdownlint-cli2@latest "**/*.md"` after changing a Markdown file.

## The conventions

@README.md
