# AutoLISP

The convention every AutoLISP file of Aggio Labs follows (`.lsp`, and the
`.mnl` a menu loads). AutoLISP has no public standard and no linter: this is
the convention of Aggio Labs, from the documentation of Autodesk, the habits of
the Lisp family and the code of AggioCad. It lives here, in
`Aggio-Labs/.github`. The rules every text file follows are in
[Files](Files.md); the names of the commands and functions of a product
(`Agl-*`, `Dyl:`...) are in the conventions of its repository.

## The Rule

- **Encoding and layout**: UTF-8 (AutoCAD 2021 and later reads it while
  `LISPSYS` is 1); 2 spaces; a form that does not fit on one line has its
  closing parenthesis on a line of its own, under the start of its form; lines
  of 120 characters at most. The formatter of the AutoLISP extension of Autodesk
  for VS Code writes it so, with the settings below.
- **Names**:
    - a function has the prefix of its product or module and a colon
      (`Agl:SuiteLoad`), a command `c:` and its name (`c:Agl-Settings`), a
      function of a single file the short prefix of that file (`dg:add`);
    - a global variable is written between stars, with its prefix
      (`*agl:startms*`), and only when it must outlive the function that sets
      it;
    - a local variable says what it holds (`lst`, `ent`, `str` are fine for a
      short function, `layname` better than `ln` in a long one), and never takes
      the name of a function or constant of AutoLISP (`t`, `pi`, `list`,
      `angle`, `length`, `type`).
- **Every variable a function sets is declared**: after the `/` of its
  arguments (`(defun Agl:X (arg / a b)`), unless it is a global (between stars,
  with its prefix). A helper defined inside another function that sets a local
  of its caller says so in its comment.
- **Commands that leave AutoCAD as they found it**: a command that changes
  system variables saves them and gives them back, in its own `*error*`
  handler, declared local, so Escape restores them too; it groups its changes
  in one undo (`_.undo` `_begin` and `_end`, or `vla-StartUndoMark`); it ends
  with `(princ)`, so nothing is echoed. AutoCAD commands are called by their
  international names (`"_.-layer"`, `"_y"`), so they run in every language.
- **Ordered**: the header; `(vl-load-com)` and the globals of the file, each
  with its comment; the functions, each before the functions that call it, in
  sections (`;;---=={ Functions }==---;;`, or `;#region` and `;#endregion`
  around the parts of a long file, which VS Code folds); then the main command
  of the file, then its other commands.
- **Commented for a reader who does not know the code**, since the repositories
  are public, with the semicolons of the Lisp family:
    - the file starts with its header (see [Files](Files.md)), in `;;` lines:
      its name and what it holds, then the copyright and the licence, then the
      commands it defines and what they do;
    - every `defun` is preceded by its `;;;` block: what the function does,
      each argument (`;;; ent - the entity name of the polyline`), what it
      returns, and its effects (a system variable, the drawing, a global, a
      file); for a command, what the user sees and is asked;
    - `;;` comments inside the code, at its indentation, say why, not what the
      next line plainly does; a short `;` comment may follow a value at the end
      of its line;
    - comments and names are in English.
- **Third-party code** (the functions of Lee Mac, gileCAD...) is kept as it
  comes, with its author and licence (see [Files](Files.md)); a copy of one of
  its functions keeps its name and its credit.

## In Each Repository

- The formatter of the AutoLISP extension (`autodesk.autolispext`) takes these
  settings, so every editor formats alike (where a repository keeps them, in
  its own editor settings or not, is its choice):

  ```json
  {
    "autolispext.format.CloseParenthesisStyle": "New line with outer indentation",
    "autolispext.format.LongListFormatStyle": "Fill to margin",
    "autolispext.format.MaxLineChars": 120,
    "autolispext.format.NarrowStyleIndent": 2
  }
  ```

- The repository checks what a tool can check, with a script of its own run
  before each commit and in its workflow: the parentheses balanced, the header
  of each file, every variable set declared local or global, the commands of
  AutoCAD called by their international names. AutoCAD does not run in GitHub:
  a file that loads without error is tried in AutoCAD by a person.
- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: AutoLISP has no linter to catch a variable left global, the most common
bug of the language (a value kept from one command to the next); declaring
every local, and a script that checks it, catches it. A collaborator reads the
`;;;` block of a function as the documentation it would get from any other
language, and the same formatter gives every file the same look (Samuel,
2026-12-13).*
