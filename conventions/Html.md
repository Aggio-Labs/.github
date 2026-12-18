# HTML

The convention every HTML page of Aggio Labs follows: the pages written by hand
(the docs of a tool) and those a program writes (a docs website). It lives here,
in `Aggio-Labs/.github`, with its settings
(`.github/linters/.htmlvalidate.json`). The rules every text file follows are
in [Files](Files.md).

## The Rule

- **Valid HTML5**, checked by [html-validate](https://html-validate.org) in its
  latest version, with the rules of `html-validate:standard` and those of
  `.htmlvalidate.json`.
- **Written alike**: `<!DOCTYPE html>`, `<html lang="...">`, `<meta
  charset="utf-8">`; elements and attributes in lower case, values in double
  quotes, void elements without a slash (`<br>`, `<img ...>`); 4 spaces, one
  element a line for the blocks (`<p>`, `<li>`, `<tr>`).
- **Structure, not looks**: the elements say what the content is (`<nav>`,
  `<table>`, `<code>`, `<kbd>`); how it looks is in the CSS (see
  [CSS](Css.md)), never in a `style` attribute or an attribute of HTML 4
  (`align`, `width` on a cell).
- **Readable by everyone**: every picture has an `alt` that says what it shows,
  every link a text that says where it leads (never *here*), every table its
  header cells (`<th>`).
- **Comments**: a page written by hand needs few, `<!-- -->` for what a reader
  of the source must know (a part a program fills in, a part kept for an old
  link). A page a program writes starts with a comment that names that program,
  and is never edited by hand.

## In Each Repository

- `.github/linters/.htmlvalidate.json` is an exact copy of the one of
  `Aggio-Labs/.github`, never edited apart.
- Check before each commit that changes a page: `npx html-validate@latest -c
  .github/linters/.htmlvalidate.json --ext htm,html <folders>`; a program that
  writes pages checks what it wrote the same way.
- A page of a third party kept as it comes (a licence, the docs of a library)
  is left out of the folders given to the check.
- `.github/workflows/html.yml` calls the shared workflow, which checks
  the pages (a third-party page is left out in
  `.htmlvalidateignore`) with the settings of `Aggio-Labs/.github`, and fails when
  the copy of the repository differs from them (the template *HTML (Aggio
  Labs)* of the Actions tab writes it):

  ```yaml
  jobs:
    html:
      uses: Aggio-Labs/.github/.github/workflows/html.yml@main
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: a valid page shows the same in every browser and reader, and a tool finds
what the eye misses (a cell closed twice, a picture without a text); the look
kept in the CSS changes once for every page (Samuel, 2026-12-13).*
