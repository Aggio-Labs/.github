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
| [Files](conventions/Files.md) | Language, encoding, line ends, indentation, width, header of every text file | `.editorconfig`, `.gitattributes` |
| [Markdown](conventions/Markdown.md) | Every Markdown file | `.markdownlint.jsonc` |
| [Credits](conventions/Credits.md) | The services, models and libraries of others a product uses, credited in its README and on its website | |
| [C#](conventions/CSharp.md) | The plugins in .NET | `.editorconfig` (`[*.cs]`), `.github/linters/stylecop.json` |
| [Python](conventions/Python.md) | The scripts that build, check and publish | `.github/linters/ruff.toml` |
| [AutoLISP](conventions/AutoLisp.md) | The programs for AutoCAD | The settings of the formatter, in the convention |
| [HTML](conventions/Html.md) | The pages of the docs | `.github/linters/.htmlvalidate.json` |
| [CSS](conventions/Css.md) | The style sheets | `.github/linters/.stylelintrc.json` |
| [Web Design](conventions/WebDesign.md) | The look of the web apps: colours, font, shapes, home page | The colours and the names of the properties, in the convention |
| [PowerShell](conventions/PowerShell.md) | The scripts of a setup or a computer | `.github/linters/PSScriptAnalyzerSettings.psd1` |
| [TypeScript](conventions/TypeScript.md) | The web apps, the Workers, the settings of Vite | `.github/linters/eslint.config.js`, `.github/linters/.prettierrc.json` |
| [Svelte](conventions/Svelte.md) | The components of a web app | The settings of TypeScript |
| [GDScript](conventions/GDScript.md) | The games and the modules made with Godot | `.gdlintrc` |
| [Godot Shaders](conventions/GodotShader.md) | The shaders of Godot | `.github/linters/.clang-format` |
| [Shell](conventions/Shell.md) | The scripts of macOS and Linux | None: ShellCheck and shfmt need none |
| [GitHub Actions](conventions/GitHubActions.md) | The workflows | None: actionlint needs none |

Each repository keeps an exact copy of the settings of the languages it uses,
at the same path, and its `AGENTS.md` names these conventions; a change is made
here, then copied to each repository.

## The Folders

| Folder or file | What it holds |
| --- | --- |
| `AGENTS.md` | What an AI model reads first in this repository |
| `profile` | The profile page of the organization |
| `assets/brand` | The brand kit: logos, banners and the program that draws them |
| `assets/web` | What the web apps copy: the menu that goes from one to another |
| `conventions` | The conventions, one file per subject |
| `.github/linters` | The settings of the linters, copied into each repository |
| `.github/workflows` | The workflows the repositories call, one per convention: `files.yml`, `markdownlint.yml`, `python.yml`, `html.yml`, `css.yml`, `powershell.yml`, `typescript.yml`, `gdscript.yml`, `shell.yml`, `actions.yml`, and `checks.yml`, which runs them in one job |
| `workflow-templates` | The templates of those workflows |
| `rulesets` | The rulesets each repository imports |
| `.editorconfig`, `.gitattributes`, `.markdownlint.jsonc` | The settings every repository copies |
| `.gdlintrc` | The settings of gdlint, copied by the repositories that use Godot |
| `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md` | What GitHub gives a repository that has none of its own |
