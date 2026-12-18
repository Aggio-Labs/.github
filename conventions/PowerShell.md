# PowerShell

The convention every PowerShell script of Aggio Labs follows (the scripts that
build a setup or prepare a computer). It lives here, in `Aggio-Labs/.github`,
with its settings (`.github/linters/PSScriptAnalyzerSettings.psd1`). The rules
every text file follows are in [Files](Files.md).

## The Rule

- **The rules of PSScriptAnalyzer**, checked by
  [PSScriptAnalyzer](https://github.com/PowerShell/PSScriptAnalyzer) in its
  latest version with `PSScriptAnalyzerSettings.psd1`: its default rules, but
  `PSAvoidUsingWriteHost` (a build script speaks to the person who runs it), and
  its rules of layout.
- **Written alike**: 4 spaces, the opening brace on the line of its statement,
  one space around an operator, the full names of the commands and their
  parameters (`Get-ChildItem -Path`, never `gci` or `ls`), with the casing of
  PowerShell; approved verbs for a function (`Get-`, `Set-`, `New-`...).
- **Runs the same everywhere**: Windows PowerShell 5.1 and PowerShell 7, unless
  the script says otherwise; `$ErrorActionPreference = 'Stop'` at the top, so a
  step that fails stops the script.
- **Ordered and commented**:
    - the file starts with its header comment (see [Files](Files.md)), then its
      help, a comment block `<# ... #>` with `.SYNOPSIS`, `.DESCRIPTION`,
      `.PARAMETER` for each parameter and `.EXAMPLE`, so `Get-Help` shows it;
    - then `param(...)`, the settings, the functions (each with its own help
      block), then the steps of the script in the order they run;
    - `#` comments say why, not what the next line plainly does, in English.

## In Each Repository

- `.github/linters/PSScriptAnalyzerSettings.psd1` is an exact copy of the one
  of `Aggio-Labs/.github`, never edited apart.
- Check before each commit that changes a script: `Invoke-ScriptAnalyzer -Path
  . -Recurse -Settings .github/linters/PSScriptAnalyzerSettings.psd1` (`Install-Module
  PSScriptAnalyzer` once); `Invoke-Formatter` fixes the layout.
- `.github/workflows/powershell.yml` calls the shared workflow, which checks
  the scripts with the settings of `Aggio-Labs/.github`, and fails when
  the copy of the repository differs from them (the template *PowerShell (Aggio
  Labs)* of the Actions tab writes it):

  ```yaml
  jobs:
    powershell:
      uses: Aggio-Labs/.github/.github/workflows/powershell.yml@main
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: a script that builds a release runs on the computer of each collaborator
and in the workflows: the rules of PSScriptAnalyzer are those of the team of
PowerShell, and its help block lets anyone run a script without reading it
(Samuel, 2026-12-13).*
