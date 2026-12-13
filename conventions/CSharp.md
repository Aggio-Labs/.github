# C\#

The convention every C# file of Aggio Labs follows. It lives here, in
`Aggio-Labs/.github`, with its settings: the `[*.cs]` section of
`.editorconfig` and `.github/linters/stylecop.json`. The rules every text file follows
(encoding, indentation, width, header) are in [Files](Files.md).

## The Rule

- **The conventions of .NET**: the
  [C# coding conventions](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/coding-conventions)
  and the
  [identifier names](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/identifier-names)
  of Microsoft, with these choices:
    - braces on a line of their own (Allman), 4 spaces;
    - `using` directives at the top, outside the namespace, `System` first;
    - PascalCase for types, methods, properties, events, constants and public
      fields; `I` before an interface, `T` before a type parameter; camelCase
      for parameters and locals; `_camelCase` for private and internal fields,
      static or not;
    - the accessibility always written (`private`), `this.` never;
    - `var` when the type is plain on the same line (`new`, a cast), the type
      written otherwise;
    - one statement a line; a short guard may stay on one line without braces
      (`if (doc == null) return;`), but a statement on several lines always has
      its braces, and so do all the branches of an `if` when one has them;
    - parentheses around the operations whose order a reader could doubt
      (`(a * b) + c`);
    - the structures, constants and functions of Windows called through
      P/Invoke keep their Windows names (`cbSize`, `SWP_NOACTIVATE`), in a
      class of their own (`NativeMethods`), where the naming rules are silenced
      with their reason.
- **Ordered**: a type lists its members in the order of StyleCop: constants,
  fields, constructors, finalizers, delegates, events, enums, interfaces,
  properties, indexers, methods, nested types; in each, public first, then
  internal, protected and private, and static before instance. A file holds one
  main type, named as the file, with the small types only it uses.
- **Commented for a reader who does not know the code**, since the repositories
  are public:
    - every file starts with its header (see [Files](Files.md)): its name and
      what it holds, then the copyright and the licence;
    - every type, and every member that is not private, has an XML comment
      (`///`): a `<summary>` that says what it is or does, its `<param>` and its
      `<returns>`, and `<remarks>` for what a caller must know (a side effect,
      when it must run, what it costs). The summary says what, never repeats
      the name (*Gets the name* is not a comment);
    - a private member has a `///` or `//` comment when its name does not say
      it all;
    - inside a method, `//` comments say **why**: a choice, a limit of
      AutoCAD, a bug worked around, never what the next line plainly does;
    - comments and names are in English.
- **The same result in every language of Windows and AutoCAD**: a number or a
  date written to a file, to the Lisp or to the registry, or read from them, is
  formatted and parsed with `CultureInfo.InvariantCulture`; a text shown to the
  user, with `CultureInfo.CurrentCulture`, written out; texts compared for the
  program with `StringComparison.Ordinal` (or `OrdinalIgnoreCase`). The
  analyzers CA1304, CA1305, CA1307, CA1309, CA1310 and CA1311 check it.
- **Newer forms of C#** (file-scoped namespace, `new()`, collection
  expressions, patterns) are taken in new code and proposed by the editor,
  never imposed on code that works: a change that only modernizes is a commit
  of its own.
- **Checked by the build**: each project turns on the analyzers of .NET
  (`AnalysisLevel` `latest-Recommended`), the code style
  (`EnforceCodeStyleInBuild`), the XML comments (`GenerateDocumentationFile`)
  and StyleCop (`StyleCop.Analyzers`), with every rule but those that go
  against the choices above (the list and the reason of each is in
  `.editorconfig`). A warning is fixed or, when it is right there, silenced at
  that place with `[SuppressMessage]` and its `Justification`, never for a
  whole project.

## In Each Repository

- `.editorconfig` holds the `[*.cs]` section of the one of
  `Aggio-Labs/.github` with the rest of its copy (see [Files](Files.md)), and
  `.github/linters/stylecop.json` is an exact copy of the one of
  `Aggio-Labs/.github`.
- A `Directory.Build.props` above the projects (in the folder that holds
  them, not at the root) turns the checks on for all of them, the path of
  `stylecop.json` relative to it:

  ```xml
  <Project>
    <PropertyGroup>
      <AnalysisLevel>latest-Recommended</AnalysisLevel>
      <EnforceCodeStyleInBuild>true</EnforceCodeStyleInBuild>
      <GenerateDocumentationFile>true</GenerateDocumentationFile>
    </PropertyGroup>
    <ItemGroup>
      <PackageReference Include="StyleCop.Analyzers"
                        Version="1.2.0-beta.556" PrivateAssets="all" />
      <AdditionalFiles Link="stylecop.json" Include=
        "$(MSBuildThisFileDirectory)../.github/linters/stylecop.json" />
    </ItemGroup>
  </Project>
  ```

- `dotnet format` fixes the layout, the style and most StyleCop rules, one
  project and one rule at a time (`dotnet format style --diagnostics IDE0055`),
  in commits of their own.
- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: the repositories are public, and a collaborator must read a C# file of
Aggio Labs as easily as one of .NET itself: the conventions of Microsoft are
those every C# programmer knows, and the editors apply them by themselves. An
XML comment shows in the tooltip of every editor, where a `//` comment above a
member shows nowhere. AutoCAD runs in every language: a number written
`2,5` by a French Windows and read by an English one is the most likely bug of
a plugin, and a rule of the build finds it before a user does (Samuel,
2026-12-13).*
