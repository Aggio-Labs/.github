# New Repository

What a new repository of Aggio Labs starts with, so that people and AI models
(Claude Code, Codex, Cursor, Copilot, Gemini...) find in it, from its first
commit, what the repository is, the conventions it follows and the checks it
runs. It lives here, in `Aggio-Labs/.github`, with the files a new repository
copies.

## The Rule

- A repository is created in the organization `Aggio-Labs`, **public**, its
  name in PascalCase with the product first (`AggioCad.bundle`,
  `Assistant-forAutocad`), with a description of one sentence and its topics.
- Its first commit, on `main`, holds the files below; its work then follows
  [Git](Git.md) from the second commit on.

### The Files It Starts With

| File | What it holds |
| --- | --- |
| `README.md` | What it is, for whom, how to install or use it, in plain words; the banner of the brand kit when it is a product |
| `LICENSE` | The licence chosen by the owner (GNU GPL v3 for AggioCad) |
| `AGENTS.md` | The entry point of every AI model (below) |
| `CLAUDE.md` | `# Claude Code` then `@AGENTS.md`, and nothing else (and `@CONVENTIONS.md` when the repository has one) |
| `CONVENTIONS.md` | The rules of this repository only, each with its reason; the rules of a language are not repeated, it points here |
| `.editorconfig`, `.gitattributes` | The copies of [Files](Files.md), then its own lines |
| `.markdownlint.jsonc` | The copy of [Markdown](Markdown.md) |
| `.github/workflows/markdown.yml` | The call of the shared check of Markdown |
| The settings of its languages | `stylecop.json` ([C#](CSharp.md)), `ruff.toml` ([Python](Python.md)), `.htmlvalidate.json` ([HTML](Html.md)), `.stylelintrc.json` ([CSS](Css.md)), `PSScriptAnalyzerSettings.psd1` ([PowerShell](PowerShell.md)) |
| `.gitignore` | What a tool makes (builds, caches, settings of a computer) |
| `.vscode/extensions.json` | The extensions that apply these settings: `EditorConfig.EditorConfig`, `DavidAnson.vscode-markdownlint`, and those of its languages (`charliermarsh.ruff`, `ms-dotnettools.csdevkit`, `autodesk.autolispext`...) |
| `CHANGELOG.md` | What is new for the users, once it has releases |

### AGENTS.md

It only points to the rules, which live in the conventions:

```markdown
# <Name>

Instructions for any AI model or coding agent working in this repository (Claude
Code, Codex, Cursor, Copilot, Gemini...). `CLAUDE.md` only imports this file.

<What this repository is, in two or three sentences.>

## Read the conventions first

- [CONVENTIONS.md](CONVENTIONS.md): the rules of this repository.
- The conventions of Aggio Labs, in
  <https://github.com/Aggio-Labs/.github/tree/main/conventions>: Git, Files,
  Markdown, and those of the languages used here (<C#, Python...>).

## Checks to run

<The commands to run before each commit, one a line.>
```

### The Settings of GitHub

- General: only **Allow merge commits**; **Automatically delete head
  branches**; Issues on.
- Rules: the rulesets of [Git](Git.md) imported (`rulesets/main.json`,
  `rulesets/branch-names.json`).
- Security: Dependabot alerts, secret scanning and push protection, private
  vulnerability reporting, all free for a public repository.
- Actions: the workflows read only (`contents: read`) unless one says why it
  writes.

## What Applies by Itself

- The files of `Aggio-Labs/.github` that GitHub gives every repository of the
  organization that has none of its own: `CONTRIBUTING.md` (what a contributor
  reads first, pointing to these conventions), the template of a pull request
  (`.github/PULL_REQUEST_TEMPLATE.md`), `FUNDING.yml`.
- The shared workflows (`uses: Aggio-Labs/.github/.github/workflows/...@main`)
  and the template of the Actions tab, which a new repository proposes.

*Why: an AI model reads only what the repository gives it; with `AGENTS.md` and
the copies of the settings in place from the first commit, every model and
every editor follows the conventions of Aggio Labs without being told again in
each project (Samuel, 2026-12-13).*
