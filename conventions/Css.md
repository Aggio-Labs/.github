# CSS

The convention every style sheet of Aggio Labs follows. It lives here, in
`Aggio-Labs/.github`, with its settings (`.github/linters/.stylelintrc.json`).
The rules every text file follows are in [Files](Files.md).

## The Rule

- **The standard of Stylelint**, checked by [Stylelint](https://stylelint.io)
  in its latest version with `stylelint-config-standard`, but for
  `no-descending-specificity` (a sheet ordered by the parts of a page breaks it
  without a bug).
- **Written alike**: 4 spaces, one declaration a line, a blank line between
  rules; class names in kebab-case (`.window-picture`); colours in the notation
  of the standard (`#fff`, `rgb(0 0 0 / 50%)`).
- **Ordered and commented**: the sheet starts with its header comment (see
  [Files](Files.md)); the custom properties (`--accent`), then the elements,
  the parts of a page in the order they appear, then the media queries
  (`prefers-color-scheme`, the widths); each part starts with a comment that
  names it (`/* The header: the logo and the language */`).
- **One value, one place**: a colour or a size used twice is a custom property
  of `:root`, so a theme (the dark mode) changes it once.

## In Each Repository

- `.github/linters/.stylelintrc.json` is an exact copy of the one of
  `Aggio-Labs/.github`, never edited apart.
- Check before each commit that changes a sheet: `npm install --global
  stylelint stylelint-config-standard` once, then `stylelint --config
  .github/linters/.stylelintrc.json --config-basedir "$(npm root -g)"
  "**/*.css"` (in bash or PowerShell; `--config-basedir` is where the
  `extends` of the settings is found, which `npx` does not give); `--fix`
  fixes most of what it finds, in a commit of its own.
- `.github/workflows/css.yml` calls the shared workflow, which checks
  the sheets with the settings of `Aggio-Labs/.github`, and fails when
  the copy of the repository differs from them (the template *CSS (Aggio
  Labs)* of the Actions tab writes it):

  ```yaml
  jobs:
    css:
      uses: Aggio-Labs/.github/.github/workflows/css.yml@main
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: one sheet styles every page of a website, so its order and its comments
are what lets a collaborator find the rule of a part of a page; the standard of
Stylelint is the one its users know (Samuel, 2026-12-13).*
