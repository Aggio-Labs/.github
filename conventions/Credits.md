# Credits

The convention every repository of Aggio Labs follows to credit what it uses of
others: the services it runs on, the models and data it uses, the libraries and
fonts it ships. It lives here, in `Aggio-Labs/.github`.

## The Rule

- **Every product credits what it uses of others**, in a section **Credits**
  of its README, before its licence, and on its website when it has one (its
  page about the product, in each language of the site):
    - the services it runs on or calls (hosting, servers, APIs, sign-in);
    - the features of a platform it relies on (an API built into a browser,
      into AutoCAD);
    - the models and the data it uses, even when they run on the computer of
      the user;
    - the libraries and the fonts that reach the users, and the main tools that
      build it (its framework, its language).

  The tools used only while writing it (a linter, an editor) are not credited.
- **Each credit says**:
    - its name, linked to the page of its platform or to its documentation;
    - who makes it, and its licence when it has one (*MIT*, *CC BY 4.0*);
    - **what the product uses it for**, in a sentence a user understands (*the
      small server of the sign-in*, *translates the messages of the commits*).

  In a README, a table of three columns: *What*, *By*, *What it is used for*.
- **What a licence asks for is given**: the name of the author, of the licence,
  a link (CC BY, Apache 2.0, the SIL Open Font License); a licence that asks for
  its text keeps it beside the files (`public/fonts/OFL.txt`).
- **No endorsement**: a line under the credits says the product is not
  affiliated with these companies or projects, and that their names and marks
  belong to their owners. Their logos are not shown without their leave.
- **Kept up to date**: a pull request that adds or removes a service, a model
  or a library changes the credits in the same pull request, in the README and
  on the website, in every language.

## In Each Repository

- Its README has the section **Credits**, before **Licence**.
- Its website, when it has one, credits the same list, with the same links.
- Its `AGENTS.md` names this convention, so every AI model follows it.

*Why: a product of Aggio Labs stands on the work of others, often free; saying
who made it and what it is used for thanks them, follows what their licences
ask, and tells a user which services see their data (Samuel, 2026-12-19).*
