---
title: 编辑本 Wiki
description: 如何添加笔记、语录、日期和页面——可以自己动手，也可以让 AI 助手帮忙。
source_hash: cd18687adcc3
---

本站的所有内容都是仓库里的纯文本文件，所以修改起来很容易——可以手动改，也可以让 AI（比如
Claude）来改。给 AI 的说明写在仓库根目录的 **`AGENTS.md`** 里；AI 助手会自动读取它。

## 让 AI 添加笔记 {#asking-an-ai-to-add-notes}

好的请求是这样的：

- *“把我笔记本 10-3 第 1–6 页的笔记（附 PDF）加到第 5 单元。”*
- *“添加 Ms. Boppana 的这句语录：'…'。”*
- *“第 6 次考试 (Exam #6) 改到 12 月 22 日了——更新一下倒计时。”*
- *“根据这些照片，在第 6 单元新建一页讲原电池 (galvanic cells) 的内容。”*

AI 会把扫描件拆分成单页图片，按照我笔记本的书写习惯（RICE 表、☆ 行、公式框……）写出页面，
把它们加进导航，自动更新[公式](../formulas.md)页面，记录上课日期，并运行构建检查。

## 文件都在哪里 {#where-things-live}

| 我想要…… | 要编辑的文件 |
|---|---|
| 修改或添加笔记 | `docs/units/<unit>/<page>.md`（新页面还要改 `site.yml` 里的 `nav:`） |
| 添加老师语录 | `data/quotes.yml` |
| 修改问候语 | `data/greetings.yml` |
| 修正单元/考试日期 | `data/schedule.yml` |
| 添加参考 PDF | 放进 `docs/assets/resources/`，并加到 `data/resources.yml` |
| 添加扫描的笔记本 | `python tools/add_notebook.py "Notebook.pdf" --id 10-3` |
| 修改外观 | `docs/assets/css/wiki.css`（样式）、`wiki/templates/`（页面布局） |

## 手动编写页面 {#writing-pages-by-hand}

1. 把 `tools/templates/topic.md` 复制到对应的单元文件夹。
2. 填写 front matter（标题、单元、内容来自笔记本的哪几页）。
3. 写笔记——☆ 行、公式框、分栏的写法见[样式指南](style-guide.md)；烧杯、图表、RICE 表和路易斯结构
   (Lewis structures) 的画法见[图表参考](diagrams.md)。
4. 把页面加到 `site.yml` 的 `nav:` 里。
5. 用 `python -m wiki serve` 预览，再用 `python -m wiki build --strict` 检查（它能发现没有公式框的页面、
   失效的链接或图表里的拼写错误等问题）。

## 发布 {#publishing}

推送到 `main` 分支后，网站会自动重新构建并发布（大约一分钟）。

## 网站是怎样构建的 {#how-the-site-is-built}

这个 wiki 在 `wiki/` 文件夹里有自己的小型生成器（纯 Python，不用主题框架）：它读取 `site.yml`、
`docs/` 里的 Markdown 页面和 `data/` 里的数据文件，把生成好的网站写到 `site/`。每个页面都有面包屑导航、
列出其笔记本页码的信息框、目录、相关页面链接、“链接到此页的页面”以及搜索索引。

## 在手机上当作 App 使用 {#using-it-as-an-app-on-a-phone}

在 iPhone 上用 **Safari** 打开本站，点 **分享**，再点 **添加到主屏幕**。之后它就像 App 一样打开，
而且没有网络也能用：每个笔记页面都会保存在手机上，笔记本扫描件和 PDF 打开过一次后也会被保存
（也可以在 **设置 → 全部保存以供离线使用** 中一次性保存）。发布新笔记后，App 下次联网时就会获取更新；
如果看起来内容过时了，可以使用 **设置 → 清除缓存并刷新**。在 App 里，底部的标签栏可以前往首页、笔记、
搜索、公式和已保存页面。
