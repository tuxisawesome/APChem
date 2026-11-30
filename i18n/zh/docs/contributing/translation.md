---
title: 翻译本 Wiki
description: 本 wiki 的简体中文版是如何运作的，以及让每个页面都保持翻译完整的规则。
source_hash: 7084947c1469
---

整个 wiki 也提供**简体中文 (Simplified Chinese)** 版本，位于 `zh/`。访问者默认看到的是自己电脑所用的语言，
也可以通过页脚或[设置](../settings.md)里的链接切换语言。每个英文页面都有对应的中文版，构建时会检查这些中文版
是否完整、是否是最新的。

## 译文放在哪里 {#where-the-translations-live}

中文源文件放在 `i18n/zh/` 里，目录结构与英文源文件一一对应：

| 英文 | 中文 |
|---|---|
| `docs/units/03-equilibrium/rice-tables.md` | `i18n/zh/docs/units/03-equilibrium/rice-tables.md` |
| `snippets/solubility-charts.md` | `i18n/zh/snippets/solubility-charts.md` |
| `data/schedule.yml`（还有 greetings、resources、notebooks、elements） | `i18n/zh/data/schedule.yml` |
| `site.yml`（网站名称、导航分组标题） | `i18n/zh/site.yml` |
| `wiki/templates/`、`wiki/markers.py`、`wiki.js` 里的按钮和标签 | `i18n/zh/ui.yml` |

老师语录（`data/quotes.yml`）**不**翻译：它们保持 Ms. Boppana 说的原话。

## 让译文保持最新 {#keeping-translations-up-to-date}

每个翻译文件都存有它所依据的英文文件的 `source_hash`。如果英文文件改了，或者新增了页面，
`python -m wiki build --strict` 就会**失败**，直到中文版也更新为止。所以英文笔记的每一处改动都要配上
中文笔记的相应改动。

1. **新页面：** `.venv/bin/python tools/i18n.py scaffold docs/units/…/new-page.md` 会把它复制到
   `i18n/zh/`，并给每个标题加上锚点（`{#id}`）。然后翻译这份副本。
2. **修改过的页面：** `.venv/bin/python tools/i18n.py diff docs/units/…/page.md` 会显示自上次翻译以来英文
   改了什么。把中文改成与之一致，然后运行
   `.venv/bin/python tools/i18n.py stamp docs/units/…/page.md`。
3. **检查：** `.venv/bin/python tools/i18n.py status` 会列出所有缺失的、过时的或结构不一致的内容
   （例如少了一个列表项、公式、表格行或数字）。

## 翻译规则 {#translation-rules}

**翻译意思，而不是逐字翻译**
:   写出中文学生能看懂的自然中文，就像一位好老师讲解时那样。不要逐字照搬英文的语序。

**一点都不能丢**
:   英文里的每一句话、每个项目符号、每个表格行、每个例题步骤、每个单位、每个 ☆ 要点、每条分隔线、每个图表标签
    和每条注释，中文里都必须有。不要概括，也不要添加新内容。

**关键术语中英并列**
:   AP 考试是英文的，所以关键术语在每一节第一次出现时写成 中文 (English) 的形式，例如
    平衡常数 (equilibrium constant)；定义列表中的每个术语也都这样写
    （`**勒夏特列原理 (Le Châtelier's principle)**`）。之后只写中文即可。

**所有记号保持原样**
:   数学式、`\ce{…}` 化学式、数字、单位、有效数字、变量名以及笔记本里的记号
    （RICE、LB acid/base、`HOH`、$K_c(\text{REV})$、`#X`、∴）都保持不变。数学式里只有 `\text{…}` 中的文字
    可以翻译。

**保持结构不变**
:   标题保留各自的 `{#id}`。提示框（`!!! formula "…"`、`!!! example "…"`）、`{.star}`、分栏、
    链接、片段引用和 `<!-- wiki:… -->` 标记都留在原位：只翻译标题和文字。在图表代码块里只翻译标签文字，
    绝不翻译键名、化学式或数字。

**老师语录保留英文**
:   `!!! teacher` 框里的语录保持原样；只翻译语录周围的文字。

**Front matter**
:   翻译 `title` 和 `description`。`tags`、`unit`、`sources`、`dates` 以及其他键都保持原样。
