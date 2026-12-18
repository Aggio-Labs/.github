# Svelte

The convention every Svelte component of Aggio Labs follows, and the modules
that use its runes (`.svelte.ts`). It lives here, in `Aggio-Labs/.github`, with
its settings, shared with [TypeScript](TypeScript.md)
(`.github/linters/eslint.config.js` and `.prettierrc.json`). The script of a
component follows [TypeScript](TypeScript.md); its styles follow [CSS](Css.md);
the rules every text file follows are in [Files](Files.md).

## The Rule

- **Svelte 5 and its runes**, in its latest version, checked by
  `svelte-check` (its warnings fixed, never left) and by ESLint with the
  recommended rules of eslint-plugin-svelte:
    - the props read with `$props()`, typed by an `interface Props` whose
      every prop has its `/** */` comment; never `export let`;
    - the state in `$state`, what follows from it in `$derived`; `$effect` only
      to reach outside of Svelte (a canvas, a timer, `localStorage`), never to
      set a state from another;
    - a component tells its parent by a callback prop (`onpick`), never by
      `createEventDispatcher`; the events of an element are its attributes
      (`onclick={...}`), never `on:click`;
    - a `Map`, a `Set` or a `Date` that changes is the one of `svelte/reactivity`
      (`SvelteMap`), or a new one is set in its place.
- **Written alike**, as Prettier writes it with `prettier-plugin-svelte`: 4
  spaces, the script and the markup indented inside their tags, lines of 120
  characters at most, an element with many attributes one attribute a line;
  an element with no content closes itself (`<input />`, `<Logo />`), as the
  docs of Svelte write it, unlike a page of [HTML](Html.md).
- **Ordered**: the header comment, `<script lang="ts">` (the imports, `Props`
  and `$props()`, the state, what is derived, the functions), then the markup.
  A component holds one part of a page; one that outgrows a screen is cut in
  smaller components.
- **The styles in a sheet**, never in a `<style>` of a component nor a `style`
  attribute (but for a value computed, as a custom property: `style:--width`),
  so Stylelint checks them all and a theme changes them in one place (see
  [CSS](Css.md)).
- **Safe and readable by everyone**: never `{@html}` on a text that comes from
  outside (a commit, a name, an answer of an API), Svelte escapes the rest;
  every `{#each}` has its key (`(repository.id)`); the warnings of
  accessibility of Svelte (`a11y_...`) are fixed: a button for what is clicked,
  a label for each field, an `alt` for each picture.
- **Commented**: the component starts with its header, an HTML comment of 4
  spaces that gives its name, what it shows, then its copyright and licence
  (see [Files](Files.md)); its script is commented as in
  [TypeScript](TypeScript.md); the markup needs few comments.
- **Names**: a component in `PascalCase.svelte`, a module of runes in
  `camelCase.svelte.ts`, a callback prop `on` and a verb in lower case
  (`onpick`, `onclose`), as the events of HTML.

## In Each Repository

- The settings, the `devDependencies`, the scripts and the checks of
  [TypeScript](TypeScript.md), with `svelte-check` in `npm run check`
  (`svelte-check --tsconfig ./tsconfig.app.json`) and the Svelte packages in
  the `devDependencies`.
- `.github/workflows/typescript.yml` checks the components too.
- `.vscode/extensions.json` proposes the extension of Svelte
  (`svelte.svelte-vscode`), which shows the warnings of `svelte-check` as one
  writes.
- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: the runes say in the code what changes and what follows from it, where
Svelte 4 guessed it; one way to pass data and events, and the styles kept in a
sheet, let a collaborator read any component of any app of Aggio Labs at once
(Samuel, 2026-12-18).*
