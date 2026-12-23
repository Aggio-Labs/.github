# Web Design

The look the web applications of Aggio Labs share: Bandolo, Trama, Ordito and
those to come. It lives here, in `Aggio-Labs/.github`. How a sheet is written is
in [CSS](Css.md), how a page is written in [HTML](Html.md).

It does not cover <https://aggiolabs.com>, which is not an application and keeps
a look of its own (it shares the font and the blue of the brand), nor the
plugins of AutoCAD, which follow the look of AutoCAD.

## The Rule

- **One colour for each application**, everything else neutral. The colour is
  only on the bar, the mark, the bullets, the note, the links and the main
  button.
- **One font**, Space Grotesk, for the titles, the text and the buttons.
- **One home page**, simple and centred, in the same order everywhere.

### The Colours

| Application | Bar | Action | Note | Action on dark | Note on dark |
| --- | --- | --- | --- | --- | --- |
| Bandolo | `#06423c` | `#0b6b62` | `#e0efec` | `#5cc9bb` | `#0d2a2a` |
| Trama | `#0a1f4f` | `#0b3fa8` | `#e3e8f5` | `#9dbaff` | `#1b2a52` |
| Ordito | `#5c260b` | `#b04a18` | `#f8e8e0` | `#f0875a` | `#2e1a12` |

- **Bar** is the bar at the top, in light and in dark mode, its text white.
- **Action** is the main button (its text white, in light and in dark mode),
  the mark, the bullets and the links. In dark mode, the mark, the bullets and
  the links take **Action on dark**.
- **Note** is the background of the note, its text in the colour of the text.
- A new application takes a colour no other has, added to this table first.

| Neutral | Property | Light | Dark |
| --- | --- | --- | --- |
| Background | `--background` | `#f6f8fc` | `#191919` |
| Cards, fields, second buttons | `--surface` | `#fff` | `#252525` |
| Text | `--text` | `#141b2b` | `#f2f2f2` |
| Quiet text | `--text-muted` | `#525d72` | `#adadad` |
| Lines | `--line` | `#d5dbe8` | `#3b3b3b` |

- The greys of the dark mode have no tint, so they go with the colour of any
  application. No other dark blue or black is used for a background.
- **A colour that means something stays with its application**: the zones of
  Bandolo, the branches of Trama, the materials of Ordito, an error. It is
  never the only sign: a text or a shape says the same.
- The contrast of a text with its background is at least 4.5 to 1.

### The Font

- Space Grotesk, weights 400 and 600 only, its files copied from
  `assets/brand/police` with `OFL.txt` and served by the application, never by
  another server; `system-ui, sans-serif` behind it. It is credited (see
  [Credits](Credits.md)).
- Code, and only code, is in the font of the system for code
  (`ui-monospace, monospace`).
- The text is 15 px at least, 14 px for the bar and the end of the page. The
  name on the home page is 32 px, weight 600, line height 1.1, letter spacing
  -0.02em.

### The Shapes

- The corners are of 8 px for the buttons, the fields and the notes, 14 px for
  the cards, 24 px for the white square of the mark (104 px wide).
- A button is at least 44 px high. A screen has **one** button in the colour of
  the application; the others are on `--surface` with a line of `--line`.
- No gradient; a line separates, not a shadow.

### The Bar

The same on every page, 52 px high: on the left, the mark and the short name of
the application (*Bandolo*, not *Bandolo - Organigramme à bulles*), which open
the menu of the applications; on the right, the language. An application adds
its own controls between the two.

### The Bar of the Browser

The colour of a page stays in the page: the bar and the tabs of the browser
keep a neutral grey, on every website of Aggio Labs (the applications,
<https://aggiolabs.app> and <https://aggiolabs.com>). Every page has, in its
`<head>`, these two lines in this order:

```html
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#1c1c1e">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#f2f2f2">
```

- They are written in the HTML, never added or changed by a script: Vivaldi on
  a phone or a tablet reads them only once.
- They are not left out: a browser without them may choose a colour of its own
  from the page. The dark one is first, for a browser that reads only one.
- A web manifest takes the same grey (`"theme_color": "#1c1c1e"`).
- The bar of the page is never `position: fixed` or `sticky`: Safari since
  version 26 can take the colour of such an element for its own bar.

### The Menu of the Applications

The mark, the name and a small arrow are one button. It opens, under the bar, a
menu that goes from one application to another, the same in each:

| Entry | Address | French | English |
| --- | --- | --- | --- |
| Bandolo | <https://bandolo.aggiolabs.app/> | Un programme en bulles | A program in bubbles |
| Ordito | <https://ordito.aggiolabs.app/> | Un bâtiment en mots | A building in words |
| Trama | <https://trama.aggiolabs.app/> | Un dépôt GitHub en graphe | A GitHub repository as a graph |
| (last, under a line) | <https://aggiolabs.app/> | Toutes les applications d'Aggio Labs | All the applications of Aggio Labs |

- The order never changes (alphabetical), and the application open is in it
  too, on the colour of its note, with `aria-current="page"`: it leads to its
  home page. Each mark is in the colour of its application.
- The names are never translated; an application in other languages translates
  the sentences. In English, the last entry leads to
  <https://aggiolabs.app/en/>.
- The links open in the same tab. An application that holds work not saved
  saves it, or asks, before it is left.
- It closes with Escape, a touch outside it, or its button. It is made with the
  `popover` of HTML, which does this without a script. Safari before 18.3 does
  not close it on a touch outside: the button does.
- On a phone it is as wide as the screen, less 12 px on each side, 340 px at
  most; each entry is at least 44 px high.
- It is copied from `assets/web/app-menu.html` and `assets/web/app-menu.css`.
  Only the mark and the name of the button, the entry open and the language
  change. A framework may write the same elements its own way.
- A new application is added to this table and to these two files first, then
  to each application.

### The Home Page

Centred, in this order:

1. the mark, in its white square;
2. the name;
3. one sentence that says what it does;
4. three points, each starting with its main word in weight 600;
5. the main button;
6. a note, when there is something to know first, or a project to resume;
7. one or two second buttons (an example, a demo, the projects);
8. what tells more (a picture, how it works), further down the page;
9. the end of the page: *Une application libre d'Aggio Labs* / *A free and
   open source application by Aggio Labs*.

The screens where one works (a diagram, a graph, a model in 3D) keep their own
layout; they follow the colours, the font, the shapes and the bar.

## In Each Repository

- The sheet names the values once, as custom properties of `:root` (see
  [CSS](Css.md)), with these names. For Bandolo:

  ```css
  :root {
      --bar: #06423c;
      --action: #0b6b62;
      --accent: #0b6b62;
      --note: #e0efec;
      --background: #f6f8fc;
      --surface: #fff;
      --text: #141b2b;
      --text-muted: #525d72;
      --line: #d5dbe8;
      --radius: 8px;
      --radius-large: 14px;

      color-scheme: light dark;
      font-family: "Space Grotesk", system-ui, sans-serif;
  }

  @media (prefers-color-scheme: dark) {
      :root {
          --accent: #5cc9bb;
          --note: #0d2a2a;
          --background: #191919;
          --surface: #252525;
          --text: #f2f2f2;
          --text-muted: #adadad;
          --line: #3b3b3b;
      }
  }
  ```

  `--action` is the main button, the same in both modes; `--accent` is the
  mark, the bullets and the links.
- A page is looked at before it is merged, on a phone (390 px wide) and on a
  computer, in light and in dark mode.
- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: the applications looked like the work of different people (three greys,
two fonts, an orange button whose white text was hard to read); one simple page
and one font say they are of the same family, and a colour for each says which
one is open (Samuel, 2026-12-23).*
