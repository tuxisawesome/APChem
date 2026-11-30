"""`<!-- wiki:NAME arg=value -->` markers, expanded before Markdown conversion.

Each function returns Markdown (or raw HTML blocks) that replaces the marker line.
  formulas                 every formula box from docs/units/**, grouped by unit → page
  quotes                   all quotes from data/quotes.yml
  units                    cards for all units (data/schedule.yml)
  unit-header unit=N       date / exam chips for a unit
  unit-pages unit=N        cards for the topic pages of a unit
  syllabus unit=N          syllabus outline for a unit
  resources                PDF cards with Preview / Download
  notebooks                cards for the scanned notebooks
  scans nb=ID              thumbnail gallery of one notebook
  tags                     every tag with the pages that use it
  glossary                 every definition-list term from the topic pages, A–Z (Glossary page)
  molar-mass               the Molar Mass Calculator (element data: data/elements.yml, via wiki-data)
"""
from __future__ import annotations

import datetime as dt
import html
import re

from .util import esc, fmt_pages, icon, nice_date, parse_date, parse_pages, relurl, slugify


def _block(h: str) -> str:
    """Wrap raw HTML so Python-Markdown treats it as a block."""
    return "\n\n" + h.strip() + "\n\n"


def m_formulas(site, page, args):
    t = site.t
    out, all_items, used = [], [], set()
    page.formula_ids = []
    groups = []
    for u in site.data["schedule"].get("units", []):
        n = int(u["number"])
        pages = [p for p in site.topic_pages() if int(p.meta.get("unit", 0) or 0) == n and p.src in site.formulas]
        if pages:
            groups.append((u, pages))
    for u, pages in groups:
        n = int(u["number"])
        unit_label = t("Unit {n}", n=n)
        out.append(f'<div class="formula-unit" data-unit="{n}" data-title="{esc(unit_label)} · {esc(u["title"])}" markdown>\n')
        out.append(f'## {unit_label} · {u["title"]} {{ #unit-{n} }}\n')
        for p in pages:
            link = site.page_rel(page, p.src)
            out.append('<div class="formula-group" markdown>\n')
            out.append(f"### [{p.title}]({link})\n")
            for fm in site.formulas[p.src]:
                anchor = base = "fx-" + fm["id"][2:]
                k = 2
                while anchor in used:
                    anchor, k = f"{base}-{k}", k + 1
                used.add(anchor)
                all_items.append((fm["title"], anchor, fm.get("en_title")))
                page.formula_ids.append(anchor)
                extra = " memorize" if fm["memorize"] else ""
                body = "\n".join(("    " + ln) if ln else "" for ln in fm["body"].split("\n"))
                out.append(f'!!! formula{extra} "{fm["title"]}"\n{body}\n\n'
                           f'    [{icon("arrow-top-right")} {t("In my notes")}]({link}#{fm["id"]}){{ .formula-src }}\n')
            out.append("</div>\n")
        out.append("</div>\n")
    if not groups:
        return (f'!!! note "{t("No formulas yet")}"\n    '
                f'{t("Formulas from the notes pages will appear here automatically.")}\n')
    # A–Z by the English name (a translation lists "中文名 (English name)")
    sort_name = lambda x: x[2] or x[0]
    items = sorted(all_items, key=lambda x: re.sub(r"[^a-z0-9]", "", html.unescape(sort_name(x)).lower()) or sort_name(x))
    idx, letter = ['<div class="az-index">'], None
    for title, anchor, en_title in items:
        first = (re.sub(r"[^A-Za-z]", "", en_title or title)[:1] or "#").upper()
        if first != letter:
            if letter is not None:
                idx.append("</div>")
            idx.append(f'<div class="az-group"><span class="az-letter">{esc(first)}</span>')
            letter = first
        label = f"{title} ({en_title})" if en_title and en_title != title else title
        idx.append(f'<a href="#{anchor}">{esc(label)}</a>')
    idx.append("</div></div>")
    # unit chips + print button (wiki.js → initFormulaFilter)
    total = len(all_items)
    chips = [f'<button type="button" class="qt-chip fx-unit" data-unit="all" aria-pressed="true">{t("All units")} <span>{total}</span></button>']
    for u, pages in groups:
        n, count = int(u["number"]), sum(len(site.formulas[p.src]) for p in pages)
        chips.append(f'<button type="button" class="qt-chip fx-unit" data-unit="{n}" aria-pressed="false" '
                     f'title="{esc(t("Unit {n}", n=n))} · {esc(u["title"])}">{esc(t("Unit {n}", n=n))} · {esc(u.get("short") or u["title"])} <span>{count}</span></button>')
    # custom formula sheets saved in the browser (wiki.js → initFormulaFilter fills these in)
    chips.append('<button type="button" class="qt-chip fx-unit fx-unit-sheet" data-unit="sheet" aria-pressed="false" hidden>'
                 f'{icon("file-document-edit-outline")}<b class="fx-chip-name">{esc(t("My formula sheet"))}</b> <span>0</span></button>')
    mine = (f'<section class="fx-my" aria-label="{esc(t("My formula sheets"))}" hidden>'
            f'<div class="fx-my-head"><p class="fx-my-title">{icon("file-document-edit-outline")} {esc(t("My formula sheets"))}</p>'
            f'<span class="fx-my-note">{esc(t("Saved in this browser · always prints on 2 pages or fewer"))}</span></div>'
            '<div class="fx-my-row">'
            f'<select class="fx-my-pick" aria-label="{esc(t("Choose a formula sheet"))}"></select>'
            f'<input type="text" class="fx-my-name" maxlength="60" aria-label="{esc(t("Sheet name"))}" placeholder="{esc(t("Name this sheet"))}">'
            f'<button type="button" class="btn fx-my-new">{esc(t("New sheet"))}</button>'
            f'<button type="button" class="btn danger fx-my-del">{esc(t("Delete"))}</button></div>'
            '<div class="fx-my-meter"><div class="fx-my-bar" aria-hidden="true"><span></span></div>'
            '<p class="fx-my-status" aria-live="polite"></p></div>'
            '<div class="fx-my-row">'
            f'<button type="button" class="btn fx-my-view">{icon("eye-outline")}<span>{esc(t("Show this sheet"))}</span></button>'
            f'<button type="button" class="btn fx-my-addall">{esc(t("Add all showing"))}</button>'
            f'<button type="button" class="btn fx-my-clear">{esc(t("Clear sheet"))}</button></div>'
            f'<p class="fx-my-hint">{t("Tap <b>+ Sheet</b> on any formula below to put it on the sheet you’re building. The sheet shrinks its text to stay on one double-sided page, and stops taking formulas once the text would get too small to read.")}</p>'
            '</section>')
    head = ('<div class="formula-tools"><input type="search" class="formula-filter" '
            f'placeholder="{esc(t("Filter formulas… (e.g. Kp, molarity, q)"))}" aria-label="{esc(t("Filter formulas"))}"></div>'
            f'<div class="fx-bar"><div class="fx-units" role="group" aria-label="{esc(t("Show the formulas from one unit"))}">{"".join(chips)}</div>'
            f'<button type="button" class="btn btn-primary fx-print">{icon("printer")}<span class="fx-print-label">{esc(t("Print all {n} formulas", n=total))}</span></button></div>'
            + mine +
            f'<details class="az-details"><summary>{esc(t("A–Z index of formula names"))}</summary>' + "".join(idx) + "</details>"
            f'<p class="fx-empty" hidden>{esc(t("No formulas match. Clear the filter or pick another unit."))}</p>')
    return _block(head) + "\n".join(out)


QUOTE_CATS = [  # (category, filter label, section heading, anchor, one-line intro)
    ("quote", "Ms. Boppana", "Ms. Boppana's quotes", "quotes-boppana", "Things she said in class."),
    ("saying", "Sayings", "Classroom sayings", "quotes-sayings", "Lines from class worth remembering for the AP exam."),
    ("mnemonic", "Mnemonics", "Mnemonics", "quotes-mnemonics", "Memory tricks. The highlighted letters are the first letters of the list."),
]


def _mnemonic_html(text: str) -> str:
    """Highlight the first letter of each word: "No Smoking Pot" → N·S·P."""
    return re.sub(r"(?<![\w⁻])([A-Za-z])", r'<span class="mn-l">\1</span>', esc(text))


def _quote_card(site, page, q) -> str:
    t = site.t
    cat = q.get("category", "quote")
    text = _mnemonic_html(q["text"]) if cat == "mnemonic" else esc(q["text"])
    who = q.get("who") or ("Ms. Boppana" if cat == "quote" else t("From class"))
    foot = [f'<span class="qcard-who">{esc(who)}</span>']
    if q.get("context"):
        foot.append(f'<span class="qcard-ctx">{esc(q["context"])}</span>')
    links = []
    src = q.get("source") or {}
    if src.get("nb") and src.get("page"):
        nb, pg = str(src["nb"]), int(src["page"])
        links.append(f'<button type="button" class="source-chip" data-nb="{esc(nb)}" data-pages="{pg}" '
                     f'data-base="{esc(relurl(page.url, "assets/scans/"))}" data-title="{esc(site.nb_title(nb))}" '
                     f'title="{esc(t("See it in my notes"))}">{icon("notebook-outline")}<span>{esc(site.nb_title(nb))} · {esc(t("p. {n}", n=pg))}</span></button>')
        topics = [site.pages[s] for s in dict.fromkeys(site.citations.get((nb, pg), [])) if s in site.pages and site.pages[s].is_topic]
        for t in topics[:2]:
            links.append(f'<a class="qcard-topic wiki-link" href="{esc(relurl(page.url, t.url))}">{icon("arrow-top-right")}{esc(t.title)}</a>')
    if links:
        foot.append(f'<span class="qcard-links">{"".join(links)}</span>')
    return (f'<figure class="qcard qcard-{esc(cat)}" id="{esc(q["id"])}" data-qcat="{esc(cat)}">'
            f'<span class="qcard-mark" aria-hidden="true">“</span>'
            f'<blockquote class="qcard-text">{text}</blockquote>'
            f'<figcaption class="qcard-foot">{"".join(foot)}</figcaption></figure>')


def m_quotes(site, page, args):
    t = site.t
    quotes = site.data["quotes"]
    if not quotes:
        return t("No quotes yet. Add them to `data/quotes.yml`.") + "\n"
    counts = {c: sum(1 for q in quotes if q.get("category", "quote") == c) for c, *_ in QUOTE_CATS}
    first = quotes[0]
    spotlight = (
        '<section class="quote-spotlight" id="quote-spotlight" aria-live="polite">'
        f'<div class="qs-kicker" id="qs-kicker">{esc(t("Quote of the day"))}</div>'
        f'<blockquote class="qs-text" id="qs-text">{esc(first["text"])}</blockquote>'
        '<div class="qs-foot">'
        f'<div class="qs-who" id="qs-who">— {esc(first.get("who", "Ms. Boppana"))}</div>'
        '<div class="qs-actions">'
        f'<a class="btn" id="qs-find" href="#{esc(first["id"])}">{icon("arrow-down")}{esc(t("Find it below"))}</a>'
        f'<button type="button" class="btn btn-primary" id="qs-shuffle">{icon("refresh")}{esc(t("Another"))}</button>'
        '</div></div></section>')
    chips = [f'<button type="button" class="qt-chip" data-qfilter="all" aria-pressed="true">{esc(t("All"))} <span>{len(quotes)}</span></button>']
    chips += [f'<button type="button" class="qt-chip" data-qfilter="{c}" aria-pressed="false">{esc(t(label))} <span>{counts[c]}</span></button>'
              for c, label, *_ in QUOTE_CATS if counts[c]]
    tools = (f'<div class="quote-tools"><div class="qt-filters" role="group" aria-label="{esc(t("Show"))}">{"".join(chips)}</div>'
             f'<label class="qt-search">{icon("magnify")}<input type="search" id="qt-search" placeholder="{esc(t("Search quotes…"))}" '
             f'aria-label="{esc(t("Search quotes"))}" autocomplete="off"></label></div>'
             f'<p class="qt-empty" id="qt-empty" hidden>{esc(t("No quotes match that."))}</p>')
    out = [_block(spotlight + tools)]
    for cat, _label, heading, anchor, intro in QUOTE_CATS:
        qs = [q for q in quotes if q.get("category", "quote") == cat]
        if not qs:
            continue
        out.append(f"\n## {t(heading)} {{ #{anchor} }}\n")
        cards = "".join(_quote_card(site, page, q) for q in qs)
        out.append(_block(f'<div class="quote-group" data-qcat="{cat}"><p class="qg-intro">{esc(t(intro))}</p>'
                          f'<div class="quote-grid">{cards}</div></div>'))
    return "\n".join(out)


def _unit_status(u):
    today = dt.date.today()
    s = parse_date(u["start"])
    ex = parse_date((u.get("exam") or {}).get("date", u["end"]))
    if s and today < s:
        return "upcoming"
    if ex and today > ex:
        return "done"
    return "current"


def m_units(site, page, args):
    counts = {}
    for p in site.topic_pages():
        counts[int(p.meta.get("unit", 0) or 0)] = counts.get(int(p.meta.get("unit", 0) or 0), 0) + 1
    cards = []
    for u in site.data["schedule"].get("units", []):
        n = int(u["number"])
        status = _unit_status(u)
        t = site.t
        badge = {"current": t("Now"), "done": t("Done"), "upcoming": t("Upcoming")}[status]
        cnt = counts.get(n, 0)
        pages_txt = (t("{n} page of notes", n=cnt) if cnt == 1 else t("{n} pages of notes", n=cnt)) if cnt else t("No notes yet")
        href = relurl(page.url, site.u(f"units/{u['slug']}/"))
        cards.append(f'<a class="card unit-card unit-{status}" href="{esc(href)}"><span class="card-num">{n}</span>'
                     f'<span class="card-body"><span class="card-title">{esc(u["title"])} '
                     f'<span class="unit-badge unit-{status}">{badge}</span></span>'
                     f'<span class="card-meta">{nice_date(u["start"], site.lang)} – {nice_date(u["end"], site.lang)} · {esc(pages_txt)}</span></span></a>')
    return _block(f'<div class="card-grid">{"".join(cards)}</div>')


def m_unit_header(site, page, args):
    u = site.unit_by_number(args.get("unit", 0))
    if not u:
        return ""
    ex = u.get("exam") or {}
    t, lang = site.t, site.lang
    parts = [f'<span class="uh-chip">{icon("calendar-range")} {nice_date(u["start"], lang)} – {nice_date(u["end"], lang)}</span>']
    if ex:
        parts.append(f'<span class="uh-chip uh-exam">{icon("file-document-edit-outline")} {esc(ex.get("title") or t("Exam"))} · '
                     f'{nice_date(ex.get("date"), lang)}</span>')
    n = int(u["number"])
    count = sum(len(site.formulas.get(p.src, [])) for p in site.topic_pages() if int(p.meta.get("unit", 0) or 0) == n)
    fx_page = site.pages.get("formulas.md")
    if count and fx_page:
        href = esc(relurl(page.url, fx_page.url)) + f"?unit={n}"
        parts.append(f'<a class="uh-chip uh-formulas" href="{href}">{icon("function-variant")} '
                     f'{esc(t("{n} formula · print sheet", n=count) if count == 1 else t("{n} formulas · print sheet", n=count))}</a>')
    return _block(f'<div class="unit-header">{"".join(parts)}</div>')


def m_unit_pages(site, page, args):
    n = int(args.get("unit", 0))
    pages = [p for p in site.topic_pages() if int(p.meta.get("unit", 0) or 0) == n]
    if not pages:
        return (f'!!! info "{site.t("No notes yet")}"\n    '
                + site.t("Notes for this unit haven't been added yet. When they are, their pages will show up here automatically.") + "\n")
    cards = []
    for p in pages:
        srcs = ", ".join(f"{site.nb_title(s.get('nb'))} {fmt_pages(parse_pages(s.get('pages', '')), site.lang)}"
                         for s in (p.meta.get("sources") or []) if isinstance(s, dict))
        cards.append(f'<a class="card topic-card" href="{esc(relurl(page.url, p.url))}">'
                     f'<span class="card-title">{esc(p.title)}</span>'
                     f'<span class="card-desc">{esc(p.meta.get("description", ""))}</span>'
                     f'<span class="card-meta">{icon("notebook-outline")} {esc(srcs)}</span></a>')
    return _block(f'<div class="card-grid topic-grid">{"".join(cards)}</div>')


def m_syllabus(site, page, args):
    u = site.unit_by_number(args.get("unit", 0))
    if not u:
        return ""
    t = site.t
    lines = [f'???+ syllabus "{t("From the syllabus — Unit {n}: {title}", n=u["number"], title=u["title"])}"']
    for r in u.get("reading") or []:
        lines.append(f"    {icon('book-open-variant')} **{r}**\n")
    for ch in u.get("chapters") or []:
        lines.append(f"    **{ch['title']}**\n")
        lines.append(f"    | § | {t('Section')} | {t('Notes')} |")
        lines.append("    |---|---|---|")
        for s in ch.get("sections") or []:
            note = str(s.get("note", "")).replace("|", "\\|")
            lines.append(f"    | {s.get('n', '')} | {s.get('title', '')} | {note} |")
        lines.append("")
    ex = u.get("exam") or {}
    if ex:
        lines.append(f"    {icon('file-document-edit-outline')} **{ex.get('title')}** — {nice_date(ex.get('date'), site.lang)}"
                     f" ({t('covers {what}', what=ex.get('covers', ''))})")
    return "\n".join(lines) + "\n"


def m_resources(site, page, args):
    cards = []
    for r in site.data["resources"]:
        href = relurl(page.url, f"assets/resources/{r['file']}")
        ic = icon(r.get("icon") or "file-pdf-box") or icon("file-pdf-box")
        cards.append(
            f'<div class="resource-card"><div class="rc-icon">{ic}</div><div class="rc-title">{esc(r["title"])}</div>'
            f'<div class="rc-desc">{esc(r.get("description", ""))}</div><div class="rc-actions">'
            f'<button type="button" class="btn rc-preview" data-pdf="{esc(href)}" data-title="{esc(r["title"])}">{icon("eye-outline")} {esc(site.t("Preview"))}</button>'
            f'<a class="btn btn-primary" href="{esc(href)}" download>{icon("download")} {esc(site.t("Download"))}</a></div></div>')
    return _block(f'<div class="resource-grid">{"".join(cards)}</div>')


def m_notebooks(site, page, args):
    cards = []
    for n in site.data["notebooks"]:
        href = relurl(page.url, site.u(f"scans/{n['id']}/"))
        thumb = relurl(page.url, f"assets/scans/{n['id']}/thumb/p01.webp")
        cards.append(f'<a class="card nb-card" href="{esc(href)}"><img class="nb-cover" src="{esc(thumb)}" alt="" loading="lazy">'
                     f'<span class="card-title">{esc(n.get("title", n["id"]))}</span>'
                     f'<span class="card-meta">{esc(site.t("{n} pages", n=n.get("pages")))} · {esc(n.get("dates", ""))}</span></a>')
    return _block(f'<div class="card-grid">{"".join(cards)}</div>')


def m_scans(site, page, args):
    nb = str(args.get("nb", ""))
    info = next((n for n in site.data["notebooks"] if str(n["id"]) == nb), None)
    if not info:
        site.warn(f"{page.src}: wiki:scans — unknown notebook {nb!r}")
        return ""
    base = relurl(page.url, f"assets/scans/{nb}/")
    scans_base = relurl(page.url, "assets/scans/")
    title = site.nb_title(nb)
    tiles = []
    for p in range(1, int(info.get("pages", 0)) + 1):
        used = site.citations.get((nb, p), [])
        links = "".join(f'<a href="{esc(relurl(page.url, site.pages[s].url))}">{esc(site.pages[s].title)}</a>'
                        for s in used if s in site.pages)
        tiles.append(
            f'<figure class="scan-tile" id="p{p:02d}">'
            f'<button type="button" class="scan-open" data-nb="{esc(nb)}" data-title="{esc(title)}" data-pages="{p}" data-base="{esc(scans_base)}">'
            f'<img src="{base}thumb/p{p:02d}.webp" alt="{esc(site.t("{title} page {n}", title=title, n=p))}" loading="lazy"></button>'
            f'<figcaption><span class="st-num">{esc(site.t("p. {n}", n=p))}</span>{links}</figcaption></figure>')
    return _block(f'<div class="scan-grid">{"".join(tiles)}</div>')


def m_tags(site, page, args):
    tags = {}
    for p in sorted(site.pages.values(), key=lambda q: q.nav_index):
        for t in p.meta.get("tags") or []:
            tags.setdefault(str(t), []).append(p)
    if not tags:
        return site.t("No tags yet.") + "\n"
    # tags are written in English in the front matter (stable anchors); shown translated
    ordered = sorted(tags.items(), key=lambda kv: kv[0].lower())
    cloud = "".join(f'<a class="tag-chip" href="#tag-{slugify(tag)}">{esc(site.t(tag))} <span>{len(ps)}</span></a>'
                    for tag, ps in ordered)
    out = [_block(f'<div class="tag-cloud">{cloud}</div>')]
    for tag, ps in ordered:
        items = "".join(f'<li><a href="{esc(relurl(page.url, p.url))}">{esc(p.title)}</a></li>' for p in ps)
        out.append(_block(f'<section class="tag-section" id="tag-{slugify(tag)}"><h3>{icon("tag-outline")} {esc(site.t(tag))}</h3><ul>{items}</ul></section>'))
    return "".join(out)


def m_glossary(site, page, args):
    seen, items = set(), []
    for g in site.glossary:
        defs = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", " ".join(g["defs"]))).strip().lower()
        key = (g["plain"].lower(), defs)  # the same snippet included on two pages → one entry
        if key in seen:
            continue
        seen.add(key)
        items.append(g)
    t = site.t
    if not items:
        return t("No terms yet. Definition lists in the notes (`**Term**` + `:   definition`) appear here.") + "\n"

    def sort_key(g):
        # a translated term is written "中文 (English)": file it under the English word
        name = g["plain"]
        if re.search(r"[\u3400-\u9fff]", name):
            words = [w for w in re.findall(r"\(([^()]*)\)", re.sub(r"\\\(.*?\\\)", "", name))
                     if len(re.findall(r"[A-Za-z]", w)) >= 2]
            if words:
                name = words[0]
        k = re.sub(r"^[^a-z0-9]+", "", html.unescape(name).lower())
        return (k or g["plain"].lower(), g["src"])

    def letter(g):
        k = sort_key(g)[0][:1].upper()
        return k if "A" <= k <= "Z" else "#"
    items.sort(key=sort_key)
    groups: dict[str, list] = {}
    for g in items:
        groups.setdefault(letter(g), []).append(g)
    order = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"] + (["#"] if "#" in groups else [])
    gid = lambda c: "g-" + ("other" if c == "#" else c.lower())
    jump = "".join(f'<a href="#{gid(c)}">{c}</a>' if c in groups else f'<span aria-hidden="true">{c}</span>' for c in order)
    pages = len({g["src"] for g in items})
    head = (f'<div class="glossary-tools"><input type="search" class="glossary-filter" placeholder="{esc(t("Filter terms… (e.g. enthalpy, Kc, buffer)"))}" '
            f'aria-label="{esc(t("Filter the glossary"))}"><span class="gl-count" data-total="{len(items)}">'
            f'{esc(t("{n} terms from {p} pages", n=len(items), p=pages))}</span></div>'
            f'<nav class="az-jump" aria-label="{esc(t("Jump to a letter"))}">{jump}</nav>')
    out = [head]
    for c in order:
        if c not in groups:
            continue
        entries = []
        for g in groups[c]:
            src = site.pages[g["src"]]
            label = f'{esc(t("Unit {n}", n=src.meta.get("unit")))} · {esc(src.title)}' + (f' › {esc(g["heading"])}' if g["heading"] and g["heading"] != src.title else "")
            href = relurl(page.url, src.url) + (f'#{g["anchor"]}' if g["anchor"] else "")
            dds = "".join(f"<dd>{d}</dd>" for d in g["defs"])
            entries.append(f'<div class="gl-entry"><dt>{g["term"]}</dt>{dds}'
                           f'<dd class="gl-src"><a href="{esc(href)}">{icon("arrow-top-right")} {label}</a></dd></div>')
        out.append(f'<section class="gl-letter" id="{gid(c)}"><h2 class="gl-h">{c}</h2><dl class="glossary">{"".join(entries)}</dl></section>')
    out.append(f'<p class="gl-empty" hidden>{esc(t("No terms match that filter."))}</p>')
    return _block("".join(out))


def m_molar_mass(site, page, args):
    return _block(f'<div class="mm" id="molar-mass"><p class="mm-loading">{esc(site.t("Loading the calculator…"))}</p></div>')


MARKERS = {
    "formulas": m_formulas, "quotes": m_quotes, "units": m_units, "unit-header": m_unit_header,
    "unit-pages": m_unit_pages, "syllabus": m_syllabus, "resources": m_resources,
    "notebooks": m_notebooks, "scans": m_scans, "tags": m_tags, "glossary": m_glossary,
    "molar-mass": m_molar_mass,
}
