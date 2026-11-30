"""Translations: the Simplified Chinese copy of the wiki (i18n/zh/).

Layout (mirrors the English sources; see AGENTS.md → "Translations"):
  i18n/zh/docs/**.md        one file per docs/**.md page (same path)
  i18n/zh/snippets/*.md     one file per snippets/*.md
  i18n/zh/data/*.yml        translated copies of data/{schedule,greetings,resources,notebooks,elements}.yml
  i18n/zh/site.yml          site name/description/copyright + nav group titles
  i18n/zh/ui.yml            every interface string (templates, markers, wiki.js): English → Chinese

Every translated file records the hash of the English file it was translated from
(`source_hash`), so the build can tell when a translation is missing or out of date.
`check_markdown` compares the structure of a page and its translation (math, chemistry,
numbers in diagrams, boxes, lists, tables, links…) so nothing gets lost in translation.
"""
from __future__ import annotations

import hashlib
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

import yaml

from .util import ROOT

LANGS = ("en", "zh")
I18N = ROOT / "i18n"
DATA_FILES = ("schedule", "greetings", "resources", "notebooks", "elements")   # quotes stay English
LANG_LABEL = {"en": "English", "zh": "简体中文"}
HTML_LANG = {"en": "en", "zh": "zh-Hans"}
# data values that must stay exactly as in English (ids, files, numbers…)
FIXED_DATA_KEYS = {"slug", "file", "icon", "id", "s", "m", "n", "number", "start", "end", "date", "time", "pages",
                   "nb", "page", "room"}
# front matter keys a translation may change
TRANSLATED_META = {"title", "description", "source_hash"}   # tags stay English (shown through ui.yml)


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


SNIPPET_HASH_RE = re.compile(r"\A<!--\s*source_hash:\s*([0-9a-f]+)\s*-->[ \t]*\n?")


def stored_hash(text: str) -> str | None:
    """source_hash of a translated page (front matter) or snippet (first-line comment)."""
    m = SNIPPET_HASH_RE.match(text)
    if m:
        return m.group(1)
    m = re.match(r"^---[ \t]*\n(.*?)\n---", text, re.S)
    if m:
        h = re.search(r"^source_hash:\s*['\"]?([0-9a-f]+)", m.group(1), re.M)
        return h.group(1) if h else None
    return None


def strip_snippet_hash(text: str) -> str:
    return SNIPPET_HASH_RE.sub("", text, count=1)


def set_hash(text: str, h: str, snippet: bool = False) -> str:
    if snippet:
        return f"<!-- source_hash: {h} -->\n" + strip_snippet_hash(text)
    m = re.match(r"^---[ \t]*\n(.*?)\n---", text, re.S)
    if not m:
        return f"---\nsource_hash: {h}\n---\n" + text
    fm = m.group(1)
    if re.search(r"^source_hash:", fm, re.M):
        fm = re.sub(r"^source_hash:.*$", f"source_hash: {h}", fm, flags=re.M)
    else:
        fm = fm + f"\nsource_hash: {h}"
    return f"---\n{fm}\n---" + text[m.end():]


# ─── UI strings ─────────────────────────────────────────────────────────────
class UI:
    """English → translated interface strings, with {placeholders}."""

    def __init__(self, lang: str, root: Path = ROOT):
        self.lang = lang
        self.map: dict[str, str] = {}
        self.missing: set[str] = set()
        if lang != "en":
            p = root / "i18n" / lang / "ui.yml"
            if p.exists():
                d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
                self.map = {str(k): str(v) for k, v in (d.get("strings") or {}).items()}

    def __call__(self, s, **kw) -> str:
        s = str(s)
        out = s
        if self.lang != "en":
            if s in self.map:
                out = self.map[s]
            else:
                self.missing.add(s)
        for k, v in kw.items():
            out = out.replace("{" + k + "}", str(v))
        return out


JS_T_RE = re.compile(r"""\bt\(\s*(["'`])((?:\\.|(?!\1).)*?)\1""", re.S)
TPL_T_RE = re.compile(r"""\bt\(\s*(["'])((?:\\.|(?!\1).)*?)\1""")


def js_strings(js: str) -> set[str]:
    """Every literal t("…") string in wiki.js (the build checks they're all in ui.yml)."""
    out = set()
    for q, s in JS_T_RE.findall(js):
        if q == "`" and "${" in s:
            continue
        out.add(s)
    return out


@lru_cache(maxsize=None)
def js_ui_strings(root: Path = ROOT) -> frozenset:
    return frozenset(js_strings((root / "docs" / "assets" / "js" / "wiki.js").read_text(encoding="utf-8")))


# ─── data files ─────────────────────────────────────────────────────────────
def merge_data(en, tr, path=""):
    """English structure + translated strings. Returns (merged, problems)."""
    problems = []

    def walk(a, b, p, key=None):
        if isinstance(a, dict):
            if not isinstance(b, dict):
                problems.append(f"{p or 'top'}: expected a mapping")
                return a
            out = {}
            for k, v in a.items():
                if k not in b:
                    problems.append(f"{p}.{k}: missing")
                    out[k] = v
                else:
                    out[k] = walk(v, b[k], f"{p}.{k}" if p else str(k), k)
            return out
        if isinstance(a, list):
            if not isinstance(b, list) or len(a) != len(b):
                problems.append(f"{p}: has {len(b) if isinstance(b, list) else 0} items, English has {len(a)}")
                return a
            return [walk(x, y, f"{p}[{i}]", key) for i, (x, y) in enumerate(zip(a, b))]
        if isinstance(a, str) and key not in FIXED_DATA_KEYS:
            if not isinstance(b, str) or not b.strip():
                problems.append(f"{p}: should be translated text")
                return a
            return b
        if str(a) != str(b):
            problems.append(f"{p}: must stay {a!r} (got {b!r})")
        return a
    return walk(en, tr, path), problems


# ─── Markdown structure check ───────────────────────────────────────────────
FENCE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})[ \t]*([\w-]*)")
ADMON_RE = re.compile(r"^([ \t]*)(!!!|\?\?\?\+?)[ \t]+([\w-]+(?:[ \t]+[\w-]+)*)")
HEAD_RE = re.compile(r"^(#{1,6})[ \t]+\S")
LIST_RE = re.compile(r"^[ \t]*([-*+]|\d+[.)])[ \t]+\S")
DEF_RE = re.compile(r"^[ \t]*:[ \t]{2,}\S")
ATTR_RE = re.compile(r"\{:?[ \t]*(\.[\w-]+(?:[ \t]+\.[\w-]+)*)[ \t]*\}")
LINK_RE = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_CLASS_RE = re.compile(r"<(div|span|details|table|img)\b[^>]*?class=\"([^\"]*)\"")
NUM_RE = re.compile(r"-?\d+(?:\.\d+)?")
MATH_RE = re.compile(r"\$\$(.+?)\$\$|\$(?!\s)((?:\\\$|[^$\n])+?)\$", re.S)
TEXT_CMD_RE = re.compile(r"\\(?:text|textbf|textit|mathrm|operatorname|mbox)\s*\{")


def _strip_text_cmds(tex: str) -> str:
    """Drop the contents of \\text{…} (human words, translated) from TeX, keep everything else."""
    out, i = [], 0
    while True:
        m = TEXT_CMD_RE.search(tex, i)
        if not m:
            out.append(tex[i:])
            break
        out.append(tex[i:m.start()])
        depth, j = 1, m.end()
        while j < len(tex) and depth:
            depth += {"{": 1, "}": -1}.get(tex[j], 0)
            j += 1
        i = j
    tex = "".join(out)
    # words written on \ce arrows (->[sunlight], <=>[HOH][RICE table]) are text too
    tex = re.sub(r"((?:->|<=>|<-|<=>>|<<=>|=>|<->)\s*)((?:\[[^\]]*\])+)", lambda m: m.group(1) + "[]" * m.group(2).count("["), tex)
    return re.sub(r"\s+", "", tex)


def body_of(text: str) -> tuple[dict, str]:
    text = strip_snippet_hash(text)
    m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*(\n|$)", text, re.S)
    if m:
        return (yaml.safe_load(m.group(1)) or {}), text[m.end():]
    return {}, text


def structure(md: str) -> dict:
    s = {"fences": [], "fence_numbers": Counter(), "admonitions": [], "headings": [], "list_items": 0,
         "table_rows": 0, "definitions": 0, "attrs": Counter(), "links": Counter(), "html_classes": Counter(),
         "includes": [], "markers": [], "math": Counter(), "images": 0, "fence_keys": Counter()}
    fence = None
    prose = []
    for ln in md.split("\n"):
        fm = FENCE_RE.match(ln)
        if fence is not None:
            if fm and fm.group(1)[0] == fence[0] and len(fm.group(1)) >= len(fence) and not fm.group(2):
                fence = None
                continue
            s["fence_numbers"].update(NUM_RE.findall(ln.split("#")[0] if s["fences"][-1] != "mermaid" else ln))
            s["fence_keys"].update(re.findall(r"(?:^[ \t]*(?:-[ \t]*)?|[{,][ \t]*)([A-Za-z_]\w*):(?=\s)", re.sub(r'"[^"]*"', '""', ln)))   # labels, captions… none may be dropped
            continue
        if fm:
            fence = fm.group(1)
            s["fences"].append(fm.group(2) or "text")
            continue
        prose.append(ln)
        if m := ADMON_RE.match(ln):
            s["admonitions"].append(m.group(3))
        if m := HEAD_RE.match(ln):
            s["headings"].append(len(m.group(1)))
        if LIST_RE.match(ln):
            s["list_items"] += 1
        if ln.lstrip().startswith("|") and not re.match(r"^[ \t]*\|[\s:|-]+\|[ \t]*$", ln):
            s["table_rows"] += 1
        if DEF_RE.match(ln):
            s["definitions"] += 1
        for a in ATTR_RE.findall(ln):
            s["attrs"][a] += 1
        if "--8<--" in ln:
            s["includes"].append(ln.strip())
        if re.match(r"^[ \t]*<!--\s*wiki:", ln):
            s["markers"].append(re.sub(r"\s+", " ", ln.strip()))
        for tag, cls in HTML_CLASS_RE.findall(ln):
            s["html_classes"][f"{tag}.{cls}"] += 1
        s["images"] += ln.count("![")
    text = "\n".join(prose)
    text = re.sub(r"`[^`\n]*`", "", text)   # inline code (may show `$` literally)
    for a, b in MATH_RE.findall(text):
        s["math"][_strip_text_cmds(a or b)] += 1
    for target in LINK_RE.findall(text):
        s["links"][target] += 1
    return s


LABELS = {"fences": "code/diagram blocks", "fence_numbers": "numbers inside diagram blocks",
          "admonitions": "boxes (!!! …)", "headings": "headings", "list_items": "list items",
          "table_rows": "table rows", "definitions": "definitions", "attrs": "{.class} attributes",
          "links": "links", "html_classes": "HTML blocks", "includes": "snippet includes",
          "markers": "wiki markers", "math": "math", "images": "images",
          "fence_keys": "keys inside diagram/code blocks (labels, captions…)"}


def check_markdown(en_text: str, zh_text: str) -> list[str]:
    """Structural differences between an English page/snippet and its translation."""
    en_meta, en_body = body_of(en_text)
    zh_meta, zh_body = body_of(zh_text)
    problems = []
    for k in set(en_meta) | set(zh_meta):
        if k in TRANSLATED_META:
            continue
        if str(en_meta.get(k)) != str(zh_meta.get(k)):
            problems.append(f"front matter `{k}` must stay {en_meta.get(k)!r} (got {zh_meta.get(k)!r})")
    for k in ("title", "description"):
        if bool(en_meta.get(k)) != bool(zh_meta.get(k)):
            problems.append(f"front matter `{k}` is missing")
    a, b = structure(en_body), structure(zh_body)
    for key, label in LABELS.items():
        x, y = a[key], b[key]
        if x == y:
            continue
        if isinstance(x, Counter):
            lost, extra = x - y, y - x
            bits = []
            if lost:
                bits.append("missing " + ", ".join(f"{k!r}" + (f"×{v}" if v > 1 else "") for k, v in list(lost.items())[:6]))
            if extra:
                bits.append("extra " + ", ".join(f"{k!r}" + (f"×{v}" if v > 1 else "") for k, v in list(extra.items())[:6]))
            problems.append(f"{label}: " + "; ".join(bits))
        elif isinstance(x, list):
            problems.append(f"{label}: English {x if len(x) < 12 else len(x)}, translation {y if len(y) < 12 else len(y)}")
        else:
            problems.append(f"{label}: English {x}, translation {y}")
    return problems
