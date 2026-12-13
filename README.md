# .github

The profile of the Aggio Labs organization (`profile`), its brand kit
(`assets/brand`), and what every repository of Aggio Labs shares: its
conventions (`conventions`), the settings that apply them, its workflows
(`.github/workflows`, called by each repository) and their templates
(`workflow-templates`), its rulesets (`rulesets`), and the files GitHub gives
every repository that has none of its own (`CONTRIBUTING.md`, the template of a
pull request).

## The Conventions

| Convention | What it covers | Its settings |
| --- | --- | --- |
| [Git](conventions/Git.md) | Branches, commits, pull requests, releases | `rulesets/*.json` |
| [New Repository](conventions/NewRepository.md) | What a new repository starts with, for people and AI models | |
| [Files](conventions/Files.md) | Encoding, line ends, indentation, width, header of every text file | `.editorconfig`, `.gitattributes` |
| [Markdown](conventions/Markdown.md) | Every Markdown file | `.markdownlint.jsonc` |
| [C#](conventions/CSharp.md) | The plugins in .NET | `.editorconfig` (`[*.cs]`), `stylecop.json` |
| [Python](conventions/Python.md) | The scripts that build, check and publish | `ruff.toml` |
| [AutoLISP](conventions/AutoLisp.md) | The programs for AutoCAD | `.vscode/settings.json` of each repository |
| [HTML](conventions/Html.md) | The pages of the docs | `.htmlvalidate.json` |
| [CSS](conventions/Css.md) | The style sheets | `.stylelintrc.json` |
| [PowerShell](conventions/PowerShell.md) | The scripts of a setup or a computer | `PSScriptAnalyzerSettings.psd1` |

Each repository keeps an exact copy of the settings of the languages it uses
and its `AGENTS.md` names these conventions; a change is made here, then copied
to each repository.
