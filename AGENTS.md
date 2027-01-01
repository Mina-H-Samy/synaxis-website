# AGENTS.md

## Copy

- Never write English copy for the site pages. Ask Mina to provide the copy; for section titles, offer a few plain-label options and let Mina pick one or write their own.
- In mockups and previews, fill text slots with the wording already on the live site (Mina's own) or a clearly marked placeholder, never new prose. Collect new wording through the copy sheet at `_docs/copy-sheet.md`.
- When Mina asks for help with wording, put Mina's own text on the page as typed, then offer a few alternatives that stay close to it, say what each changes, and let Mina pick. Nothing unasked.
- This applies to site pages only; it does not cover design documents or chat replies.

## Previewing the site

- On this Mac the preview server started from `.claude/launch.json` cannot read the project folder under `~/Documents` ("Operation not permitted"); commands run through Bash can. So preview the site from a copy outside `~/Documents`: rsync the pages, `style.css`, `fonts/` and `img/` into the session scratchpad, point the launch configuration at that copy with a `http.server` command on 127.0.0.1:4173, and copy again after every edit.
- `.claude/launch.json` is git-ignored in this repo.
