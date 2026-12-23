# GDScript

The convention every GDScript file of Aggio Labs follows (the games and the
modules made with [Godot](https://godotengine.org)), and the files of a Godot
project around it. It lives here, in `Aggio-Labs/.github`, with its settings
(`.gdlintrc`). The shaders have [their own](GodotShader.md). The rules every
text file follows are in [Files](Files.md).

## The Rule

- **The style guide of Godot**, the
  [GDScript style guide](https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_styleguide.html),
  checked by gdlint and laid out by gdformat, both of the
  [GDScript Toolkit](https://github.com/Scony/godot-gdscript-toolkit), in the
  version made for the Godot of the project (gdtoolkit 4 for Godot 4).
- **Layout**, as gdformat writes it: lines of 100 characters at most, comments
  too; two blank lines between functions; one statement a line. It is indented
  with **tabs**, against the rule of [Files](Files.md): the editor of Godot
  writes them, and so does everyone who uses it.
- **Names**: `PascalCase` for classes, nodes and enums, `snake_case` for files,
  functions, variables and signals, `CONSTANT_CASE` for constants, the members
  of an enum and a `static var` set once when the script is loaded; a leading
  `_` for what only its script uses, a trailing `_` to keep clear of a name of
  the engine (`range_`). Names are in one language in the whole repository:
  English for a new project; a project begun in another language keeps it until
  all of it is renamed, in a pull request of its own.
- **Typed**: every parameter, every return (`-> void` too) and every variable
  whose type is not plain has its type; `:=` when the type is written on the
  same line (`var speed := 2.0`); a typed array (`Array[Node3D]`) when all its
  items are alike. A value from outside (a save, a JSON, a file) is a `Variant`
  checked before it is used.
- **Ordered** as the style guide says: `class_name`, `extends`, the comment of
  the class, the signals, the enums, the constants, the variables (`static`,
  `@export`, the others, `@onready`), then the functions: those the engine calls
  first (`_init`, `_ready`, `_process`), then the public ones, then the private
  ones. A set of functions that work together may stay together, under a
  comment that names it.
- **Rules apart from the display**: what decides of a game (its rules, its
  random draws) does not touch a node, the clock or the network, so a test runs
  it without a window; a random draw goes through a generator with a seed, so a
  test gives the same result each time.
- **GDScript only**, unless the repository says why: C# is not exported to the
  web, and C++ is compiled for each device.
- **Commented for a reader who does not know the code**:
    - the file starts with its header (see [Files](Files.md)): `#` lines that
      give its name, then its copyright and licence, before `class_name`;
    - the class has its `##` comment, right after `extends`: what the script
      holds, how it is run when it is a program (a test, a tool);
    - every function, signal, constant and variable that is not private has a
      `##` comment on the lines above it, which the editor of Godot shows in its
      help: a first sentence in the third person that says what it does
      (*Returns the next point of the path.*), then what is not plain. A
      function the engine calls (`_ready`), one whose name and types say it all,
      or a test needs none;
    - a private function that is not plain has a `#` line that says what it
      does;
    - `#` comments say why, not what the next line plainly does, on a line of
      their own unless they are a few words;
    - comments are in English, whatever the language of the game.
- **The texts the player reads** are in the languages of the game, never
  changed along with the comments.

### The Files of a Godot Project

- What Godot writes (`project.godot`, `.tscn`, `.tres`, `.import`, `.uid`,
  `export_presets.cfg`) is changed in its editor, or by hand as the editor would
  write it, and never laid out again. The `.import` and `.uid` files are
  committed with the file they go with; `.godot/` and the exports are not.
- A folder Godot must not import holds an empty `.gdignore`.
- Its images, models and sounds go through Git LFS when they are large, and
  each one that comes from someone else is credited (see [Credits](Credits.md)).
- `addons/` holds third-party code, kept as it comes.

## In Each Repository

- `.gdlintrc` at its root, where gdlint looks for it, is an exact copy of the
  one of `Aggio-Labs/.github`, never edited apart.
- `.editorconfig` has this section below `# --- This repository ---`:

  ```ini
  # GDScript and the shaders (conventions/GDScript.md): the tabs of Godot.
  [*.{gd,gdshader,gdshaderinc}]
  indent_style = tab
  max_line_length = 100

  # What Godot writes, in a format of its own.
  [{project.godot,export_presets.cfg,*.{tscn,tres,import,uid,remap}}]
  charset = unset
  indent_size = unset
  indent_style = unset
  insert_final_newline = unset
  trim_trailing_whitespace = unset
  ```

- Check before each commit that changes a script: `gdlint .` and
  `gdformat --check --line-length=100 .` (`pip install "gdtoolkit==4.*"`), then
  the tests of the repository; `gdformat --line-length=100 .` fixes the layout,
  in a commit of its own.
- `.github/workflows/gdscript.yml` calls the shared workflow, which checks the
  scripts and the shaders with the settings of `Aggio-Labs/.github`, and fails
  when a copy of the repository differs from them (the template *GDScript
  (Aggio Labs)* of the Actions tab writes it):

  ```yaml
  jobs:
    gdscript:
      uses: Aggio-Labs/.github/.github/workflows/gdscript.yml@main
  ```

- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: the style guide of Godot is what its editor writes and what its
programmers know; a type written down is an error found before the game runs;
rules kept apart from the display are tested in seconds, without a window
(Samuel, 2026-12-23).*
