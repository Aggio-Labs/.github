# Godot Shaders

The convention every shader of Aggio Labs written for Godot follows
(`.gdshader`, `.gdshaderinc`). It lives here, in `Aggio-Labs/.github`, with its
settings (`.github/linters/.clang-format`). The project around it follows
[GDScript](GDScript.md); the rules every text file follows are in
[Files](Files.md).

## The Rule

- **The style guide of Godot**, the
  [shaders style guide](https://docs.godotengine.org/en/stable/tutorials/shaders/shaders_style_guide.html),
  laid out by [clang-format](https://clang.llvm.org/docs/ClangFormat.html), as
  that guide proposes: tabs, lines of 100 characters at most, the opening brace
  on the line of its statement, braces even around a single line.
- **Names**: `snake_case` for functions, variables and uniforms,
  `CONSTANT_CASE` for constants and what the preprocessor defines; `r`, `g`,
  `b`, `a` for the parts of a colour, `x`, `y`, `z`, `w` for those of anything
  else. They are in the language of the scripts that set the uniforms.
- **Numbers** with a digit on each side of the dot (`0.5`, `1.0`).
- **Ordered**: `shader_type`, `render_mode`, the comment of the shader, the
  uniforms, the constants, the varyings, the functions, then `vertex()`,
  `fragment()` and `light()`.
- **Uniforms the editor can show**: a colour has `source_color`, a number that
  has limits has `hint_range`, a texture says how it is filtered and repeated.
- **Made for the slowest device**: a shader works in the renderer the project
  chose, and a comment says what a costly step (a texture read more than once, a
  loop) is for.
- **Commented for a reader who does not know the code**:
    - the file starts with its header (see [Files](Files.md)): `//` lines that
      give its name, what it draws and on what, then its copyright and licence;
    - every uniform whose name does not say it all has a `//` comment on the
      line above it: what it holds, its unit, what each channel of a texture
      means;
    - a function has a `//` line that says what it returns;
    - `//` comments say why, not what the next line plainly does; a number found
      by trying says so;
    - comments are in English, whatever the language of the game.

## In Each Repository

- `.github/linters/.clang-format` is an exact copy of the one of
  `Aggio-Labs/.github`, never edited apart.
- Check before each commit that changes a shader (`pip install clang-format`):

  ```sh
  git ls-files '*.gdshader' '*.gdshaderinc' | xargs clang-format \
      --style=file:.github/linters/.clang-format --dry-run --Werror
  ```

  `-i` in place of `--dry-run --Werror` fixes the layout, in a commit of its
  own. Then open the project: only Godot says whether a shader compiles.
- `.github/workflows/gdscript.yml` (see [GDScript](GDScript.md)) checks the
  shaders too.
- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: a shader is short and dense, and a number in it means nothing without the
comment that says what it does; the layout of clang-format is the one the docs
of Godot propose (Samuel, 2026-12-23).*
