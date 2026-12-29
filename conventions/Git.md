# Git

The convention every repository of Aggio Labs follows for its branches, its
commits, its pull requests and its releases, whoever works in it: a person or
an AI model. It lives here, in `Aggio-Labs/.github`, with the rulesets of
GitHub that enforce it (`rulesets`).

## The Rule

- **`main` always works**: it is what every clone pulls and every release is
  built from. Nothing reaches it but by a pull request, merged by the owner of
  the repository once the work is tried and when the owner asks for it; never
  a push, a force push or a deletion.
- **In English**: the name of a branch, the message of a commit, the title and
  the description of a pull request, the notes of a release, whatever the
  language its author speaks or the product shows. GitHub copies the title of a
  pull request into the commit that merges it, so a title in another language
  stays in the history of `main` for good. A text quoted from the product keeps
  its own language. The code follows [Files](Files.md).
- **Branches**: work of more than one small step goes on a branch made from
  `main` before its first change, named `<kind>/<what-it-does>`, in lower case
  with hyphens, that a person understands at a glance
  (`feature/object-layer-keys`, `fix/textfix-args`):
    - `feature/` a new tool or ability, `fix/` a bug fixed, `refactor/` the
      code changed without changing what it does, `docs/` the docs or the
      conventions, `chore/` the tools, workflows and settings, `release/` a
      version kept apart (`release/1.x`);
    - never a name a tool makes up (`claude/project-thread-to2rcu`,
      `copilot/fix-123`, `patch-1`): an AI model whose tool gives it such a
      name works on a branch it names by this rule instead.
- **Commits**: one commit per step that is done and leaves the product working,
  made when the step is done, never one commit for a whole session:
    - the files of the step only, staged by path (`git add <paths>`, never
      `git add -A` or `git add .`); a file made by a tool (a build output, a
      cache, a crash report) is never committed, it goes in `.gitignore`;
    - a rename is a commit of its own (`git mv`), before the file is changed,
      so that git follows its history; a change that only reformats or
      modernizes is a commit of its own too;
    - the message: a summary line in the imperative, 72 characters at most
      (*Add Object Layer Keys*), a blank line, then short lines on what changed
      and why; plain ASCII; an AI model ends it with its `Co-Authored-By` line.
- **Pushed as the work goes**: each commit is pushed to its branch at once, so
  nothing is lost with a computer or a session; an AI model pushes its work
  branch without asking, never `main`.
- **Never rewritten**: no force push, no rebase or amend of a commit already
  pushed, no hook skipped. `main` is brought into a branch by a merge
  (`git merge main`), never a rebase.
- **Tried up to date**: a branch the owner is asked to try has `main` merged
  into it first (and what is built from the code built again), so it never
  runs older code against newer files.
- **Pull requests**: one per branch, its title in the imperative, its
  description saying what changes, why, and how it was tried; its section added
  to the changelog of the repository when it has one. Merged with a merge
  commit, never squashed or rebased, so each step keeps its commit; its branch
  is deleted by GitHub once merged.
- **Releases**: the version is raised in a commit of its own; the tag
  `v<version>` is pushed by the owner, or when the owner asks for the release.

## In Each Repository

- The settings of GitHub (Settings, General): only **Allow merge commits**
  among the merge buttons, **Automatically delete head branches** on.
- The rulesets of `rulesets` (Settings, Rules, Rulesets, New ruleset, Import a
  ruleset), each a JSON file:
    - `main.json`: `main` changed only by a pull request, never deleted or
      force pushed; a repository whose workflows push to `main` adds GitHub
      Actions (`Integration` 15368) to the `bypass_actors` of its own copy,
      and says why in its conventions;
    - `branch-names.json`: a branch can be created only with a name of this
      rule (`main`, `feature/`, `fix/`, `refactor/`, `docs/`, `chore/`,
      `release/`, and those of Dependabot and GitHub Pages).

  A repository written only by a workflow (a docs website) takes
  `branch-names.json` but not `main.json`.
- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: `main` is what every clone runs and every release is built from, so it
must always work, and merging or tagging, which change what users get, stay the
owner's call; a branch named for what it does is found again in a list, where a
made-up name says nothing; one language lets anyone read the whole history,
whoever wrote it; small commits by path keep each change easy to review and
undo; a rule of GitHub applies it to every person and every AI model alike,
without being repeated in each project (Samuel, 2026-12-13).*
