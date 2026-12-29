# Files

The convention every text file of Aggio Labs follows, whatever its format: the
language it is written in, its encoding, its line ends, its indentation and its
width. It lives here, in `Aggio-Labs/.github`, with the settings that apply it
(`.editorconfig` and `.gitattributes`). The convention of each language (C#,
Python, AutoLISP...) says the rest.

## The Rule

- **In English**: the names in the code (functions, variables, classes, keys),
  the names of files and folders, the comments, the headers, and the
  conventions and `AGENTS.md` of a repository, whatever the language of the
  product:
    - the texts a user reads are in the languages of the product, and its docs
      in the one its owner picks;
    - its main `README.md` is in English. A translation goes beside it, named
      after its language (`README.fr.md`): each links to the other under the
      title, and both change in the same pull request;
    - a name others already rely on (a saved file, an address, a table or a
      secret of a server) keeps its own, with a comment that says so;
    - a project begun in another language is renamed in a pull request of its
      own, and a new name in it is in English from now on.
- **Encoding**: UTF-8 without BOM. A file whose format asks for another
  encoding (a file AutoCAD reads or writes, a CSV opened in Excel) keeps it, and
  its repository says so in its own settings.
- **Line ends**: LF in the repository; each computer gets its own in its working
  copy (CRLF on Windows), whatever its git settings (`core.autocrlf`). A file
  whose bytes are compared or read as they are (a witness file of a test, a
  file AutoCAD reads byte by byte) is marked `-text` and never converted.
- **Indentation**: spaces, never tabs: 4 by default (C#, Python, HTML, CSS,
  PowerShell, shell, Markdown lists), 2 for AutoLISP, XAML and XML, the .NET
  projects, JSON and YAML. Only [GDScript](GDScript.md) and the
  [shaders of Godot](GodotShader.md) keep the tabs their editor writes; a
  repository that has some says so in its own settings.
- **End of the file and of the lines**: every file ends with a line end; no
  line ends with a space or a tab (but in Markdown, where two spaces are a line
  break).
- **Width**: code is wrapped at 120 characters, Python at 100 (see
  [Python](Python.md)) and GDScript too, Markdown prose at 80 (see
  [Markdown](Markdown.md)). A line that cannot be cut (a URL, a long text shown
  to the user) may go past it.
- **Header**: since the repositories are public, every file of code (C#,
  Python, AutoLISP, PowerShell, GDScript, shell, a script of a workflow) starts
  with a comment that gives its name and what it holds, how it is run when it is
  a program, then its copyright and its licence (`Copyright (C) <year>
  <author>`, the licence of the repository). A file a program writes says so
  instead, and names that program.
- **Third-party code** (a library copied with its author's credit) is kept as
  it comes: never reformatted, re-encoded or re-indented, so that a new version
  can replace it and a difference with the original shows only what was
  changed on purpose. Its repository lists its folders in its own settings.

## In Each Repository

- `.editorconfig` at its root starts with an exact copy of the one of
  `Aggio-Labs/.github`, down to the line `# --- This repository ---`; below
  it, the repository adds its own sections: its third-party folders
  (`charset`, `indent_*`, `insert_final_newline` and `trim_trailing_whitespace`
  set to `unset`), the files written by AutoCAD or a tool in a format of their
  own. Visual Studio, Rider and most editors read it; VS Code reads it with the
  EditorConfig extension (`EditorConfig.EditorConfig`).
- `.gitattributes` at its root starts the same way with the lines of the one of
  `Aggio-Labs/.github` (`* text=auto`), then marks its own files `-text`.
- A file that does not follow the rule is fixed in a commit of its own (`git
  add --renormalize .` for the line ends), never in the middle of another
  change, so the history of a file shows its real changes.
- `.github/workflows/files.yml` calls the shared workflow, which checks the
  encoding, line ends, tabs and end of each file
  (`editorconfig-checker`), and fails when the shared part of `.editorconfig`
  or `.gitattributes` differs from `Aggio-Labs/.github` (the template *Files
  (Aggio Labs)* of the Actions tab writes it):

  ```yaml
  jobs:
    files:
      uses: Aggio-Labs/.github/.github/workflows/files.yml@main
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: one language for the code lets anyone, person or AI model, read and search
every repository; the same bytes on every computer, whatever the editor and the
git settings of each collaborator, so a change shows as the lines it touches and
never as a whole file rewritten; UTF-8 is what every tool reads, and AutoCAD
2021 and later reads it for AutoLISP; settings an editor applies by itself
cost nobody an effort.*
