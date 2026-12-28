# Contributing to Aggio Labs

Thank you for your help. Every repository of Aggio Labs follows the same
conventions, kept in
[`Aggio-Labs/.github`](https://github.com/Aggio-Labs/.github/tree/main/conventions):
read [Git](conventions/Git.md) and [Files](conventions/Files.md) first, then
the convention of each language you change, and the `AGENTS.md` and
`Conventions/README.md` of the repository.

In short:

- Everything but the texts a user reads is in English: names, files, comments,
  branches, commits, titles and descriptions of pull requests.
- Work on a branch made from `main`, named `<kind>/<what-it-does>`
  (`feature/`, `fix/`, `refactor/`, `docs/`, `chore/`), and open a pull
  request: nothing reaches `main` any other way.
- One commit per step, staged by path, its message a summary line in the
  imperative; never a force push or a rebase of what is pushed.
- Run the checks the `AGENTS.md` of the repository lists before each commit.
- The code is commented for a reader who does not know it: a header in every
  file, a comment on every function or member that is not private.

A question or a bug: open an issue in the repository it concerns.
