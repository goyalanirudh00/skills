# Confluence mechanics

## Convert the local draft

Write the page in markdown, then convert it to Confluence HTML:

```bash
python3 -I scripts/md2conf.py page.md > page.html
```

The script, in this skill's `scripts/` folder:

- drops the `# Title` line (the page title is set separately),
- replaces a `## Contents` section and its numbered list with the table-of-contents macro (level 2 headings),
- sizes each table's columns in proportion to their text, with a floor so short columns keep their words whole and an empty column (such as a response column) keeps room to write,
- gives side-by-side comparison tables (blank first header) equal item columns, and keeps every table at the default width.

Check the widths it prints (on stderr) and adjust by hand where a column looks cramped. The page's default content width is about 760 px. Put the column readers look up most, such as which page or owner an item belongs to, second, next to the item's name.

## Macros and tables in HTML

Use the HTML format the Confluence tools document, not storage XML.

- **Table of contents:** `<div data-type="extension" data-extension-key="toc" data-extension-type="com.atlassian.confluence.macro.core" data-parameters='{"macroParams":{"minLevel":{"value":"2"},"maxLevel":{"value":"2"}},"macroMetadata":{"schemaVersion":{"value":"1"},"title":"Table of Contents"}}'></div>`
- **Column widths:** set `data-colwidth="N"` (pixels) on every `th` and `td` in the column. Dropping it on an edit resets the table to even columns, so copy the values when changing other content.
- **Wide table:** `<table data-layout="wide">`. Use sparingly; most tables read better at default width with the key columns first.
- **Expand:** `<details><summary>Title</summary>...</details>` for detail the reader may want but does not need to review.

## Create, update and check

1. **Create as a draft** (`status: draft`) in the personal space, so the lead reviewer sees it before the client can. A draft is shared from the page's share button.
2. **Update in place** with the page id on every later round. Keep `status: draft` until the reviewer approves, since an update with `status: current` publishes the page.
3. **Re-read after each write** and confirm the macro is present and the `data-colwidth` values and layout match what was sent.
4. **After publishing,** register the page in the documentation index and link it from its ticket.
