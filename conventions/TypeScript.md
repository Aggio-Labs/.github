# TypeScript

The convention every TypeScript file of Aggio Labs follows (the code of a web
app, of a Cloudflare Worker, the settings of Vite), and the JavaScript left
around it (`svelte.config.js`). It lives here, in `Aggio-Labs/.github`, with its
settings (`.github/linters/eslint.config.js` and `.prettierrc.json`), shared
with [Svelte](Svelte.md). The rules every text file follows are in
[Files](Files.md).

## The Rule

- **Strict TypeScript**, in its latest version, checked by `tsc` (or
  `svelte-check` with Svelte): `strict`, `noUnusedLocals`,
  `noUnusedParameters` and `noFallthroughCasesInSwitch` in each
  `tsconfig.json`, `target` ES2023 or later, built by
  [Vite](https://vite.dev) for a page. A file is `.ts`; plain JavaScript only
  where a tool asks for it, typed with JSDoc (`checkJs`).
- **The recommended rules**, checked by [ESLint](https://eslint.org) in its
  latest version: those of ESLint, of
  [typescript-eslint](https://typescript-eslint.io) with the types of the code
  (`recommendedTypeChecked`), of
  [eslint-plugin-svelte](https://sveltejs.github.io/eslint-plugin-svelte/), and
  those of `eslint.config.js`.
- **Layout**, as [Prettier](https://prettier.io) writes it with
  `.prettierrc.json`: 4 spaces, lines of 120 characters at most, single quotes,
  no semicolons, a comma after the last item of a list on many lines.
- **Names**: `camelCase` for functions, variables and the constants of a module
  (`const endpoint = ...`), `PascalCase` for types, interfaces, classes and
  components, a file named after what it holds (`github.ts`,
  `GraphView.svelte`); a name says what it holds, never a letter alone but `i`
  in a loop.
- **Types, never `any`**: a value from outside (an answer of an API, a JSON
  read, a `catch`) is `unknown` or a type written for it, then narrowed; an
  `interface` for the shape of an object, a `type` for a union; an `as const`
  object instead of an `enum` (`erasableSyntaxOnly`); `import type` for what is
  only a type.
- **Errors and promises**: every promise is awaited, or marked `void` when it
  runs on its own; an error shown to the user is a class of its own
  (`class GitHubError extends Error`) with a message the user understands; a
  `catch` names what it expects, never hides an error it does not know.
- **Ordered**: the header, the imports (the packages, then the files of the
  repository), the constants and the types, then the functions, the exported
  ones first, each private one after the first that calls it.
- **Commented for a reader who does not know the code**, since the repositories
  are public:
    - the file starts with its header comment (see [Files](Files.md)): `//`
      lines that give its name, what it holds, then its copyright and licence;
    - every export (function, class, type, constant) and every member of a
      class has a `/** */` comment: a first line in the third person that says
      what it does (*Sends a GraphQL query to GitHub and returns its data.*),
      then what is not plain: what it throws, what it changes;
    - a private function has a `//` line that says what it does;
    - `//` comments say why, not what the next line plainly does;
    - comments are in English, whatever the language of the app.

## In Each Repository

- `.github/linters/eslint.config.js` and `.github/linters/.prettierrc.json` are
  exact copies of those of `Aggio-Labs/.github`, never edited apart.
- Its `package.json` lists the tools in its `devDependencies`, so every
  collaborator, every editor and the workflow run the same versions:
  `npm install --save-dev typescript eslint @eslint/js typescript-eslint globals
  prettier` (and `eslint-plugin-svelte prettier-plugin-svelte svelte-check` with
  Svelte; the shared settings load the plugins of Svelte, so a repository
  without Svelte installs them too). Its scripts (a command cannot be cut in
  JSON):

  <!-- markdownlint-disable MD013 -->
  ```json
  "check": "tsc --noEmit",
  "lint": "eslint --config .github/linters/eslint.config.js . && prettier --config .github/linters/.prettierrc.json --check \"**/*.{ts,js,svelte}\"",
  "format": "prettier --config .github/linters/.prettierrc.json --write \"**/*.{ts,js,svelte}\""
  ```
  <!-- markdownlint-enable MD013 -->

  (`check` runs `svelte-check` with Svelte, and `tsc -p` for each
  `tsconfig.json` apart, a Worker's included.)
- Check before each commit that changes the code: `npm run check` and `npm run
  lint`; `npm run format` and `npx eslint --config
  .github/linters/eslint.config.js --fix .` fix most of what they find, in a
  commit of its own.
- A file a tool writes, or a folder of third-party code, is left out in
  `.prettierignore` and by the `.gitignore` (Prettier reads both), never in
  the copies of the settings.
- `.github/workflows/typescript.yml` calls the shared workflow, which installs
  the packages of the repository (`npm ci`), runs `npm run check`, ESLint and
  Prettier with the settings of `Aggio-Labs/.github`, and fails when a copy of
  the repository differs from them (the template *TypeScript (Aggio Labs)* of
  the Actions tab writes it):

  ```yaml
  jobs:
    typescript:
      uses: Aggio-Labs/.github/.github/workflows/typescript.yml@main
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: the types find, before the user does, the field of an answer of GitHub
that is missing or the promise left unawaited; the recommended rules and the
layout of Prettier are what every TypeScript programmer knows, and the editors
apply them on saving, so a change shows only what it changes. Without
semicolons and at 120 characters, as the first code of Trama was written
(Samuel, 2026-12-18).*
