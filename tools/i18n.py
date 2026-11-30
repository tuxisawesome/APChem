#!/usr/bin/env python3
"""Keep the Simplified Chinese translation (i18n/zh/) in step with the English sources.

    .venv/bin/python tools/i18n.py status              what is missing / out of date / structurally different
    .venv/bin/python tools/i18n.py scaffold PATH…      start a translation: copy the English file to i18n/zh/
                                                       with {#id} on every heading and its source_hash
    .venv/bin/python tools/i18n.py check PATH…         compare one translation with its English file
    .venv/bin/python tools/i18n.py diff PATH           what changed in the English file since it was translated
    .venv/bin/python tools/i18n.py stamp PATH…         record that the translation now matches the English file

PATH can be the English file (docs/units/03-equilibrium/rice-tables.md, snippets/x.md, data/schedule.yml)
or its translation (i18n/zh/docs/…); `all` means every file (status/check/stamp only for check).
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import yaml  # noqa: E402

from wiki import i18n  # noqa: E402
from wiki.util import ROOT  # noqa: E402

LANG = "zh"
TR = ROOT / "i18n" / LANG


def pairs():
    """(english path, translation path, kind) for every translatable source file."""
    out = []
    for p in sorted((ROOT / "docs").rglob("*.md")):
        out.append((p, TR / "docs" / p.relative_to(ROOT / "docs"), "page"))
    for p in sorted((ROOT / "snippets").glob("*.md")):
        out.append((p, TR / "snippets" / p.name, "snippet"))
    for name in i18n.DATA_FILES:
        out.append((ROOT / "data" / f"{name}.yml", TR / "data" / f"{name}.yml", "data"))
    return out


def resolve(arg: str):
    p = (Path.cwd() / arg).resolve()
    for en, tr, kind in pairs():
        if p in (en.resolve(), tr.resolve()):
            return en, tr, kind
    sys.exit(f"Not a translatable file: {arg}")


def problems_for(en: Path, tr: Path, kind: str) -> list[str]:
    if not tr.exists():
        return ["missing translation"]
    out = []
    text = tr.read_text(encoding="utf-8")
    if kind == "data":
        d = yaml.safe_load(text) or {}
        if str(d.get("source_hash", "")) != i18n.file_hash(en):
            out.append("out of date (English changed since source_hash)")
        en_d = yaml.safe_load(en.read_text(encoding="utf-8")) or {}
        d.pop("source_hash", None)
        _, probs = i18n.merge_data(en_d, d)
        return out + probs
    if i18n.stored_hash(text) != i18n.file_hash(en):
        out.append("out of date (English changed since source_hash; see `tools/i18n.py diff`)")
    return out + i18n.check_markdown(en.read_text(encoding="utf-8"), text)


def cmd_status(args) -> int:
    bad = 0
    stale_extra = []
    for en, tr, kind in pairs():
        probs = problems_for(en, tr, kind)
        if probs:
            bad += 1
            print(f"✗ {tr.relative_to(ROOT)}")
            for p in probs:
                print(f"    {p}")
    known = {tr.resolve() for _, tr, _ in pairs()}
    for p in sorted((TR / "docs").rglob("*.md")) + sorted((TR / "snippets").glob("*.md")) if TR.exists() else []:
        if p.resolve() not in known:
            stale_extra.append(p)
    for p in stale_extra:
        bad += 1
        print(f"✗ {p.relative_to(ROOT)}\n    no English file (delete it or move it with the English page)")
    if not bad:
        print("✓ Every translation is present and up to date.")
    return 1 if bad else 0


def heading_ids(en_src: str) -> list[tuple[int, str, str]]:
    """[(level, id, plain text)] of every heading of a rendered English page, in order."""
    from wiki.core import Site
    from wiki.util import html_to_text
    site = Site(ROOT, out=ROOT / ".cache" / "scaffold")
    site.discover()
    site.build_nav()
    site.scan()
    page = site.pages[en_src]
    site.render_page(page)
    return [(int(l), i, html_to_text(t).rstrip("#").strip())
            for l, i, t in re.findall(r'<h([1-6]) id="([^"]+)"[^>]*>(.*?)</h\1>', page.html, re.S)]


def snippet_heading_ids(name: str) -> list[tuple[int, str, str]]:
    from wiki.core import Site
    from wiki.util import html_to_text
    site = Site(ROOT)
    import markdown
    from wiki.core import Page
    page = Page(src="snippet.md", path=Path("x"), meta={}, body=f'--8<-- "{name}"\n', url="x/")
    md = site.markdown_for(page)
    html = md.convert(page.body)
    return [(int(l), i, html_to_text(t).rstrip("#").strip())
            for l, i, t in re.findall(r'<h([1-6]) id="([^"]+)"[^>]*>(.*?)</h\1>', html, re.S)]


def add_heading_ids(md: str, ids: list[tuple[int, str, str]]) -> str:
    """Append {#id} to every Markdown heading, matching the rendered headings in order."""
    out, fence, k = [], None, 0
    for ln in md.split("\n"):
        fm = i18n.FENCE_RE.match(ln)
        if fence is not None or fm:
            if fence is None:
                fence = fm.group(1)
            elif fm and fm.group(1)[0] == fence[0] and not fm.group(2):
                fence = None
            out.append(ln)
            continue
        m = re.match(r"^(#{1,6})[ \t]+(.*?)[ \t]*$", ln)
        if m and "{#" not in ln:
            level, text = len(m.group(1)), re.sub(r"[*_`$\\]", "", m.group(2)).lower()
            best = None
            for j in range(k, min(k + 8, len(ids))):
                lv, hid, plain = ids[j]
                if lv != level:
                    continue
                r = difflib.SequenceMatcher(None, text, re.sub(r"[*_`$\\]", "", plain).lower()).ratio()
                if r > 0.5:
                    best = j
                    break
            if best is not None:
                out.append(f"{ln} {{#{ids[best][1]}}}")
                k = best + 1
                continue
            print(f"  ! couldn't find the id of heading: {ln}", file=sys.stderr)
        out.append(ln)
    return "\n".join(out)


def cmd_scaffold(args) -> int:
    for a in args.paths:
        en, tr, kind = resolve(a)
        if tr.exists() and not args.force:
            print(f"exists (use --force): {tr.relative_to(ROOT)}")
            continue
        tr.parent.mkdir(parents=True, exist_ok=True)
        text = en.read_text(encoding="utf-8")
        h = i18n.file_hash(en)
        if kind == "data":
            tr.write_text(f"# Translation of data/{en.name} (keep the structure; translate text values only)\n"
                          f"source_hash: {h}\n" + re.sub(r"(?m)^#.*\n", "", text), encoding="utf-8")
        elif kind == "snippet":
            tr.write_text(i18n.set_hash(add_heading_ids(text, snippet_heading_ids(en.name)), h, snippet=True),
                          encoding="utf-8")
        else:
            src = en.relative_to(ROOT / "docs").as_posix()
            m = re.match(r"^---[ \t]*\n.*?\n---[ \t]*(\n|$)", text, re.S)
            fm_end = m.end() if m else 0
            body = text[fm_end:]
            tr.write_text(i18n.set_hash(text[:fm_end] + add_heading_ids(body, heading_ids(src)), h), encoding="utf-8")
        print(f"scaffolded {tr.relative_to(ROOT)}")
    return 0


def cmd_check(args) -> int:
    targets = pairs() if args.paths == ["all"] else [resolve(a) for a in args.paths]
    bad = 0
    for en, tr, kind in targets:
        probs = [p for p in problems_for(en, tr, kind) if not p.startswith("out of date")]
        if probs:
            bad += 1
            print(f"✗ {tr.relative_to(ROOT)}")
            for p in probs:
                print(f"    {p}")
        elif args.paths != ["all"]:
            print(f"✓ {tr.relative_to(ROOT)}")
    return 1 if bad else 0


def cmd_stamp(args) -> int:
    targets = pairs() if args.paths == ["all"] else [resolve(a) for a in args.paths]
    for en, tr, kind in targets:
        if not tr.exists():
            continue
        h = i18n.file_hash(en)
        text = tr.read_text(encoding="utf-8")
        if kind == "data":
            text = re.sub(r"(?m)^source_hash:.*$", f"source_hash: {h}", text) if "source_hash:" in text \
                else f"source_hash: {h}\n" + text
        else:
            text = i18n.set_hash(text, h, snippet=(kind == "snippet"))
        tr.write_text(text, encoding="utf-8")
        print(f"stamped {tr.relative_to(ROOT)} ({h})")
    return 0


def cmd_diff(args) -> int:
    en, tr, kind = resolve(args.path)
    if not tr.exists():
        sys.exit("No translation yet: use `scaffold`.")
    text = tr.read_text(encoding="utf-8")
    want = (yaml.safe_load(text) or {}).get("source_hash") if kind == "data" else i18n.stored_hash(text)
    rel = en.relative_to(ROOT).as_posix()
    revs = subprocess.run(["git", "log", "--format=%H", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for rev in revs:
        old = subprocess.run(["git", "show", f"{rev}:{rel}"], cwd=ROOT, capture_output=True).stdout
        if hashlib.sha256(old).hexdigest()[:12] == str(want):
            new = en.read_text(encoding="utf-8").splitlines(keepends=True)
            sys.stdout.writelines(difflib.unified_diff(old.decode("utf-8").splitlines(keepends=True), new,
                                                       f"{rel} (translated, {rev[:7]})", f"{rel} (now)"))
            return 0
    sys.exit(f"Couldn't find the version with hash {want} in git history; compare the whole file instead.")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    s = sub.add_parser("scaffold")
    s.add_argument("paths", nargs="+")
    s.add_argument("--force", action="store_true")
    c = sub.add_parser("check")
    c.add_argument("paths", nargs="+")
    st = sub.add_parser("stamp")
    st.add_argument("paths", nargs="+")
    d = sub.add_parser("diff")
    d.add_argument("path")
    args = ap.parse_args(argv)
    return {"status": cmd_status, "scaffold": cmd_scaffold, "check": cmd_check,
            "stamp": cmd_stamp, "diff": cmd_diff}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
