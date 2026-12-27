# GitHub Actions

The convention every workflow of Aggio Labs follows (`.github/workflows`): the
checks, the publications, the deployments. It lives here, in
`Aggio-Labs/.github`, with the shared workflows the repositories call. The
rules every text file follows are in [Files](Files.md).

## The Rule

- **Valid**, checked by [actionlint](https://github.com/rhysd/actionlint) in
  its latest version: the syntax, the expressions, the inputs of each action,
  and each script of shell with shellcheck.
- **Read only by default**: `permissions: contents: read` at the top of every
  workflow; a job that writes asks for its own permissions (`pages: write`),
  with a comment that says why.
- **A shared check before a copy**: a check that every repository runs lives
  here, in `.github/workflows`, with `workflow_call`; a repository calls it
  (`uses: Aggio-Labs/.github/.github/workflows/<name>.yml@main`) from a
  workflow of its own, written by the template of the Actions tab, never a copy
  of its steps.
- **One job in a private repository**: GitHub bills each job there by the whole
  minute, and most checks last ten seconds. A private repository calls
  `checks.yml`, which runs them all in one job on the small runner, for a pull
  request and for `main` only, in place of one workflow per check. PowerShell
  and TypeScript keep their own. A public repository, whose jobs are free, may
  keep one workflow per check.
- **Secrets in their place**: a secret is a secret of the repository, read by
  `${{ secrets.NAME }}`, never in the file nor in a log; a setting that is not
  secret (an id, a URL) is a variable (`${{ vars.NAME }}`). A value of an event
  (a title, a branch name) reaches a script by `env`, never written in it by
  `${{ }}`, since anyone can write it.
- **Written alike**: 2 spaces (see [Files](Files.md)), the keys in the order of
  the docs of GitHub (`name`, `on`, `permissions`, `concurrency`, `jobs`); a
  step that is not plain has its `name`; an action by its major version
  (`actions/checkout@v5`), kept up to date by Dependabot.
- **Commented**: the file starts with its header comment (see
  [Files](Files.md)): what the workflow does, when it runs, the secrets and
  variables it needs, then its copyright and licence; a step or a setting that
  is not plain has a comment that says why.

## In Each Repository

- Check before each commit that changes a workflow: `actionlint` at its root
  (`brew install actionlint`, `winget install rhysd.actionlint`, or `go install
  github.com/rhysd/actionlint/cmd/actionlint@latest`).
- `.github/workflows/actions.yml` calls the shared workflow, which checks every
  workflow of the repository (the template *GitHub Actions (Aggio Labs)* of the
  Actions tab writes it):

  ```yaml
  jobs:
    actions:
      uses: Aggio-Labs/.github/.github/workflows/actions.yml@main
  ```

- In a private repository, `.github/workflows/checks.yml` calls the shared
  workflow of every check instead, with the languages it uses among `gdscript`
  (its shaders too), `shell`, `python`, `css` and `html` (the template *Checks
  in one job (Aggio Labs)* of the Actions tab writes it):

  ```yaml
  jobs:
    checks:
      uses: Aggio-Labs/.github/.github/workflows/checks.yml@main
      with:
        languages: gdscript shell
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: a workflow runs with the token of the repository and its secrets, so it
asks for no more than it needs and never runs a text that a stranger wrote; a
mistake in a workflow shows only once it runs on GitHub, where actionlint finds
it before the push (Samuel, 2026-12-18).*
