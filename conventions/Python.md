# Python

The convention every Python file of Aggio Labs follows (the scripts that build,
check and publish). It lives here, in `Aggio-Labs/.github`, with its settings
(`.github/linters/ruff.toml`). The rules every text file follows are in
[Files](Files.md).

## The Rule

- **PEP 8 and PEP 257**, checked and formatted by
  [Ruff](https://docs.astral.sh/ruff/) in its latest version, with the rules of
  `ruff.toml`: pycodestyle, Pyflakes, the order of the imports, the names of
  PEP 8, the docstrings of PEP 257, the newer forms of Python, the usual bugs
  (bugbear) and the simpler forms (simplify). Python 3.10 or later.
- **Layout**: 4 spaces, lines of 100 characters at most, single quotes (double
  in a docstring), as `ruff format` writes them.
- **Names**: `snake_case` for functions, variables and modules,
  `PascalCase` for classes, `UPPER_CASE` for the constants of a module, a
  leading `_` for what only its module uses; never `l`, `O` or `I` alone.
- **Ordered**: the header, the module docstring, the imports (standard library,
  then the others, then those of the repository), the constants, the classes
  and functions, then `main()` and `if __name__ == '__main__':` at the end. A
  function comes after those it calls, so the file reads from the details to
  the whole.
- **Commented for a reader who does not know the code**, since the repositories
  are public:
    - the file starts with its header comment (see [Files](Files.md)), then a
      module docstring that says what the script does, how it is run (its
      command line and options) and what it reads and writes; a script gives it
      to `argparse` (`description=__doc__`), so `--help` shows it;
    - every class and every function that is not private has a docstring: a
      first line in the imperative that says what it does (*Return the pages of
      a module.*), a blank line, then what its arguments are, what it returns,
      what it changes (a file written, an exit code) when that is not plain;
    - `#` comments say why, not what the next line plainly does;
    - comments and docstrings are in English.
- A program that writes a file writes it in the format of [Files](Files.md)
  (UTF-8, `newline='\n'`), or the one its format asks for, named in a comment.

## In Each Repository

- `.github/linters/ruff.toml` is an exact copy of the one of
  `Aggio-Labs/.github`, never edited apart.
- Check before each commit that changes a Python file: `ruff check --config
  .github/linters/ruff.toml .` and `ruff format --config
  .github/linters/ruff.toml --check .` (`pip install ruff`, or `uvx ruff`);
  `ruff check --fix` and `ruff format` fix most of what they find, in a commit
  of its own.
- A folder of third-party code is left out of the paths given to the check
  (`--extend-exclude`), never in the copy of `ruff.toml`.
- `.github/workflows/python.yml` calls the shared workflow, which checks
  the Python files with the settings of `Aggio-Labs/.github`, and fails when
  the copy of the repository differs from them (the template *Python (Aggio
  Labs)* of the Actions tab writes it):

  ```yaml
  jobs:
    python:
      uses: Aggio-Labs/.github/.github/workflows/python.yml@main
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: PEP 8 and PEP 257 are what every Python programmer knows, and one fast
tool checks and formats them both; a docstring is what `help()`, the editors
and `--help` show, so a collaborator can run a script of Aggio Labs without
reading it first (Samuel, 2026-12-13).*
