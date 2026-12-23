# Shell

The convention every shell script of Aggio Labs follows (`.sh`): the tools that
build, copy and test on macOS and Linux. It lives here, in `Aggio-Labs/.github`.
A script for Windows follows [PowerShell](PowerShell.md), and the steps of a
workflow [GitHub Actions](GitHubActions.md). The rules every text file follows
are in [Files](Files.md).

## The Rule

- **Short**: a shell script starts programs and copies files. One that computes,
  reads a format (JSON, XML) or grows past about 150 lines is written in
  [Python](Python.md).
- **Checked by [ShellCheck](https://www.shellcheck.net)** in its latest version,
  with all its rules; one that does not fit is turned off on its line
  (`# shellcheck disable=SC2035`), with the reason.
- **Layout**, as [shfmt](https://github.com/mvdan/sh) writes it with `-i 4 -ci`:
  4 spaces, the items of a `case` indented, lines of 120 characters at most.
- **Runs the same everywhere**: `#!/bin/sh` and only what POSIX gives, since
  macOS has an old bash; `#!/usr/bin/env bash` when the script needs an array or
  `pipefail`.
- **Stops at the first error**: `set -eu` right after the header (`set -euo
  pipefail` in bash). An error goes to the error output (`>&2`) with what to do
  about it, and the script ends with a code other than 0.
- **Safe**: every variable between double quotes (`"$folder"`); `mktemp` for a
  temporary folder, removed by a `trap ... EXIT`; before it deletes or replaces
  a folder, a script checks that it is the one it expects; no password or key in
  the script.
- **Names**: `snake_case` for functions and variables, `UPPER_CASE` for the
  variables of the environment (`GODOT`), a file in lower case with hyphens; an
  option in full (`--remove`). A project begun in another language keeps its
  names (see [GDScript](GDScript.md)).
- **Commented for a reader who does not know the code**:
    - the file starts, right after `#!`, with its header (see
      [Files](Files.md)): its name and what it does, its command line and
      options, the variables of the environment it reads, what it writes, then
      its copyright and licence;
    - every function has a `#` comment above it that says what it does and what
      its arguments are;
    - `#` comments say why, not what the next line plainly does;
    - comments are in English.

## In Each Repository

- A script is committed as a program (`git update-index --chmod=+x <file>`), and
  `.gitattributes` has `*.sh text eol=lf` below `# --- This repository ---`: a
  shell does not read the line ends of Windows.
- Check before each commit that changes a script: `shellcheck <files>` and
  `shfmt -i 4 -ci -d <files>` (`brew install shellcheck shfmt`, or `pip install
  shellcheck-py shfmt-py`); `-w` in place of `-d` fixes the layout, in a commit
  of its own.
- `.github/workflows/shell.yml` calls the shared workflow, which checks every
  `.sh` file of the repository (the template *Shell (Aggio Labs)* of the Actions
  tab writes it):

  ```yaml
  jobs:
    shell:
      uses: Aggio-Labs/.github/.github/workflows/shell.yml@main
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: a shell goes on after an error and splits a path that has a space, so a
small slip deletes the wrong folder; ShellCheck finds most of these before the
script runs (Samuel, 2026-12-23).*
