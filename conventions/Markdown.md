# Markdown

The convention every repository of Aggio Labs follows for its Markdown files.
It lives here, in `Aggio-Labs/.github`, with its settings
(`.markdownlint.jsonc`) and the workflow that checks it
(`.github/workflows/markdownlint.yml`): a change made here applies to every
repository. The conventions of a repository (its `Conventions/README.md`, its
`AGENTS.md`) point here rather than repeat it.

## The Rule

- Every Markdown file follows the rules of **markdownlint** in its latest
  version (<https://github.com/DavidAnson/markdownlint>, its `doc` folder): the
  files of each repository and those a program writes (a changelog, a README,
  the notes of a release). Every rule applies as it comes, but for the settings
  of `.markdownlint.jsonc`:
    - a list inside a list is indented by 4 (Python-Markdown, which writes the
      docs websites, nests a list only at 4 spaces);
    - a row of a table is never wrapped;
    - a heading can come back in each version of a changelog;
    - the banner of a README is in HTML (`<picture>` for its dark copy).
- The prose and the code blocks are wrapped at 80 characters: a paragraph or a
  bullet goes on over its lines, the lines of a bullet indented under it, and
  no line starts with what Markdown would read as a new block (`-`, `#`, `>`,
  `|`, a number and a dot). A picture stays on a line of its own, with a text
  that says what it shows (`![The Gallery](<path>)`). A program that reads a
  Markdown file joins its lines.
- A file that cannot follow a rule turns it off in its own first line, and the
  program that writes it says why. The notes of a release keep each bullet on
  one line, since GitHub shows each line end of a release as a line break.

## In Each Repository

- `.markdownlint.jsonc` at its root is an exact copy of the one of
  `Aggio-Labs/.github`, never edited apart: the editors and the check run by
  hand read it. A change is made here, then copied to each repository.
- Check before each commit that changes a Markdown file:
  `npx markdownlint-cli2@latest "**/*.md"`.
- `.github/workflows/markdown.yml` calls the shared workflow on each push that
  changes a Markdown file (the template *Markdown (Aggio Labs)* of the Actions
  tab writes it):

  ```yaml
  jobs:
    markdownlint:
      uses: Aggio-Labs/.github/.github/workflows/markdownlint.yml@main
  ```

  It checks the files with the settings of `Aggio-Labs/.github`, and fails when
  the copy of the repository differs from them.
- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: one style for every Markdown file of Aggio Labs, checked by a tool rather
than by eye, so a file reads the same in an editor, on GitHub and on a docs
website, and a change shows as the lines it touches; kept in one place, the rule
and its settings are the same in every repository (Samuel, 2026-12-13).*
