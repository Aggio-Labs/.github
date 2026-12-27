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
- **Its root stays short**: only what a visitor, the product or a tool must
  find there. A visitor reads the README, the licence, `AGENTS.md` and the
  changelog; the product needs its own files there (`PackageContents.xml` of an
  AutoCAD bundle); the editors find `.editorconfig`, `.gitattributes`,
  `.gitignore` and `.markdownlint.jsonc` only there. Everything else goes in a
  folder: the conventions in `Conventions`, the settings of the linters in
  `.github/linters`, the files of a tool with that tool. The README ends with a
  short map of the folders.

### The Files It Starts With

| File | What it holds |
| --- | --- |
| `README.md` | What it is, for whom, how to install or use it, in plain words, its [Credits](Credits.md), then the map of its folders; the banner of the brand kit when it is a product |
| `LICENSE` | The licence chosen by the owner (GNU GPL v3 for AggioCad) |
| `AGENTS.md` | The entry point of every AI model (below) |
| `Conventions/README.md` | The rules of this repository only, each with its reason; a larger topic in a file of its own beside it (`Conventions/<Topic>.md`); the rules of a language are not repeated, it points here |
| `.editorconfig`, `.gitattributes` | The copies of [Files](Files.md), then its own lines |
| `.markdownlint.jsonc` | The copy of [Markdown](Markdown.md) |
| `.github/workflows/` | The calls of the shared checks, from the templates of the Actions tab: `markdown.yml` and `files.yml`, then one per language it uses (`python.yml`, `html.yml`, `css.yml`, `powershell.yml`, `typescript.yml`, `gdscript.yml`, `shell.yml`), and `actions.yml` for its workflows; a private repository has `checks.yml` in their place (see [GitHub Actions](GitHubActions.md)) |
| `.github/linters/` | The copies of the settings of its languages: `stylecop.json` ([C#](CSharp.md)), `ruff.toml` ([Python](Python.md)), `.htmlvalidate.json` ([HTML](Html.md)), `.stylelintrc.json` ([CSS](Css.md)), `PSScriptAnalyzerSettings.psd1` ([PowerShell](PowerShell.md)), `eslint.config.js` and `.prettierrc.json` ([TypeScript](TypeScript.md), [Svelte](Svelte.md)), `.clang-format` ([Godot Shaders](GodotShader.md)) |
| `.gdlintrc` | The copy of [GDScript](GDScript.md), for a repository that uses Godot |
| `.gitignore` | What a tool makes (builds, caches, settings of a computer) |
| `CHANGELOG.md` | What is new for the users, once it has releases |

### AGENTS.md, and No CLAUDE.md

`AGENTS.md` is the one file every AI model reads: Codex, Cursor and Copilot
read it at the root, and Claude Code too (version 2.1.281 and later) when the
repository has no `CLAUDE.md`. So a repository has **no `CLAUDE.md`**, and no
`CLAUDE.local.md` either: with one of them, Claude Code reads it in place of
`AGENTS.md`. A person who wants instructions of their own for Claude writes
them in `~/.claude/CLAUDE.md`, or sets **Project instructions** to
`claude-md-and-agents-md` in `/config`.

`AGENTS.md` only points to the rules, which live in the conventions. It says in
words which ones to read first, for every model, and imports the core of the
conventions of the repository (`@Conventions/README.md`), which Claude Code
loads in each session (the other models read that line as a pointer):

```markdown
# <Name>

Instructions for any AI model or coding agent working in this repository (Claude
Code, Codex, Cursor, Copilot, Gemini...).

<What this repository is, in two or three sentences.>

## Read the conventions first

- [Conventions/README.md](Conventions/README.md): the rules of this repository,
  then the file of each topic it lists before changing what it covers.
- The conventions of Aggio Labs, in
  <https://github.com/Aggio-Labs/.github/tree/main/conventions>: Git, Files,
  Markdown, Credits, and those of the languages used here (<C#, Python...>).

## Checks to run

<The commands to run before each commit, one a line.>

## The conventions of this repository

@Conventions/README.md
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
each project. One entry file for every model, and a root that holds only what a
visitor looks for, keep the repository easy to understand at a glance (Samuel,
2026-12-13).*
