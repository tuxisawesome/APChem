---
title: Translating the Wiki
description: How the Simplified Chinese copy of the wiki works, and the rules for keeping every page translated.
---

The whole wiki is also available in **Simplified Chinese (简体中文)** at `zh/`. Visitors get the
language of their computer by default and can switch with the links in the footer or in
[Settings](../settings.md). Every English page has a Chinese copy, and the build checks that the copies
are complete and up to date.

## Where the translations live

The Chinese sources mirror the English ones in `i18n/zh/`:

| English | Chinese |
|---|---|
| `docs/units/03-equilibrium/rice-tables.md` | `i18n/zh/docs/units/03-equilibrium/rice-tables.md` |
| `snippets/solubility-charts.md` | `i18n/zh/snippets/solubility-charts.md` |
| `data/schedule.yml` (also greetings, resources, notebooks, elements) | `i18n/zh/data/schedule.yml` |
| `site.yml` (site name, nav group titles) | `i18n/zh/site.yml` |
| Buttons and labels in `wiki/templates/`, `wiki/markers.py`, `wiki.js` | `i18n/zh/ui.yml` |

Teacher quotes (`data/quotes.yml`) are **not** translated: they stay exactly as Ms. Boppana said them.

## Keeping translations up to date

Each translated file stores the `source_hash` of the English file it was translated from. If the
English file changes, or a new page is added, `python -m wiki build --strict` **fails** until the
Chinese copy is updated. So every change to the English notes comes with the matching change to
the Chinese notes.

1. **New page:** `.venv/bin/python tools/i18n.py scaffold docs/units/…/new-page.md` copies it to
   `i18n/zh/` with an anchor (`{#id}`) on every heading. Then translate the copy.
2. **Changed page:** `.venv/bin/python tools/i18n.py diff docs/units/…/page.md` shows what changed in
   the English since the last translation. Update the Chinese to match, then run
   `.venv/bin/python tools/i18n.py stamp docs/units/…/page.md`.
3. **Check:** `.venv/bin/python tools/i18n.py status` lists everything missing, out of date or
   structurally different (for example a missing list item, formula, table row or number).

## Translation rules

**Translate meaning, not words**
:   Write natural Chinese that a Chinese-speaking student would understand, the way a good teacher
    would explain it. Don't follow the English sentence order word for word.

**Lose nothing**
:   Every sentence, bullet, table row, worked-example step, unit, ☆ fact, divider, diagram label and
    note in the English must be in the Chinese. Don't summarize, and don't add new content.

**Key terms in both languages**
:   The AP exam is in English, so write a key term as 中文 (English) the first time it appears in a
    section, for example 平衡常数 (equilibrium constant), and in every definition-list term
    (`**勒夏特列原理 (Le Châtelier's principle)**`). After that, Chinese alone is fine.

**Keep all notation exactly**
:   Math, `\ce{…}` chemistry, numbers, units, sig figs, variable names and the notebook's notation
    (RICE, LB acid/base, `HOH`, $K_c(\text{REV})$, `#X`, ∴) stay the same. Only translate words inside
    math when they're in `\text{…}`.

**Keep the structure**
:   Headings keep their `{#id}`. Boxes (`!!! formula "…"`, `!!! example "…"`), `{.star}`, columns,
    links, snippet includes and `<!-- wiki:… -->` markers stay where they are: translate only the
    titles and text. In diagram blocks, translate the label text only, never keys, formulas or numbers.

**Teacher quotes stay English**
:   Quotes inside `!!! teacher` boxes are left as written; translate the text around them.

**Front matter**
:   Translate `title` and `description`. Keep `tags`, `unit`, `sources`, `dates` and the other keys
    exactly as they are.
