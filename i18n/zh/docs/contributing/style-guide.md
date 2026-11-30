---
title: 样式指南
description: 本 wiki 的笔记怎样书写，才能和我的笔记本保持一致。
source_hash: b397c91be6e3
---

页面可以按任何最能讲清楚内容的顺序和标题来组织——但始终要沿用**我笔记本的书写习惯**：同样的术语、
记号、列表样式、例题版式和图。本页介绍各种基本构件和规则。（给 AI 助手的同一套规则写在
`AGENTS.md` 里。）

## 页面骨架 {#page-skeleton}

每个专题页面都放在所属单元的文件夹里（`docs/units/03-equilibrium/…`），并以 front matter 开头。
新建页面时，复制 `tools/templates/topic.md` 作为起点。

```yaml
---
title: RICE Tables                      # page title (don't add a "# Heading" — the title is shown for you)
unit: 3                                 # must match the folder number
description: One sentence for cards and search.
sources:                                # which notebook pages this came from (opens the scans)
  - {nb: "1", pages: "43-46"}
dates: ["9/23/26", "9/24/26"]           # class dates, as written in the notebook
tags: [equilibrium, RICE]               # optional
---
```

然后用 `##` / `###` 标题来写笔记——选择最能讲清楚这个专题的顺序和标题即可。

## 书写规则 {#writing-rules}

1. **保留我的术语和版式。** 用 RICE（不是 ICE）、“LB acid”（LB 酸）、我写成 `HOH` 时就用 `HOH` 表示水、
   用 $[X]_0$ 表示初始浓度、$[X]_{eq}$ 表示平衡浓度、$K_c$ / $K_p$ 带上我的标记（如
   $K_c(\text{REV})$）、热化学中温度用小写 $t$、$C$（大写，热容 (heat capacity)）与
   $c$（小写，比热容 (specific heat)）要区分。
2. **科学计数法 (scientific notation)** 按我的写法：$8.8\cdot10^{-12}$（用 `\cdot`，不用 ×）。
3. 每一步都**带上单位**：$\frac{0.00435\ \text{mol}}{2\ \text{L}} = 0.002175\text{M}$。
4. **写成 wiki，而不是草稿笔记。** 使用普通的项目符号列表（子要点用嵌套列表）或完整的句子——不要用
   → 或 ↳ 开头。把标签式的笔记改写成**定义列表**或**表格**（规则、词汇、比较），每一节开头写一句简短的
   引言，并把关键术语加粗。箭头只用于化学和数学（反应式、像 g → mol → g 这样的换算链）。
   - **不要单独写 “ex.”**——把例题放进 `!!! example "Example: …"` 框里，或在表格中用*例子*一栏，
     或者写“例如，……”。
5. **悄悄改正错误**——修正错误的化学知识和拼写，但保留原有结构。
6. **每个方程或常数都放进公式框**（见下文）——[公式](../formulas.md)页面就是由它们生成的。

## 化学与数学 {#chemistry-math}

| 写法 | 效果 |
|---|---|
| `$\ce{N2 + 3H2 <=> 2NH3}$` | $\ce{N2 + 3H2 <=> 2NH3}$ |
| `$\ce{HCl(aq) -> H+ + Cl-}$` | $\ce{HCl(aq) -> H+ + Cl-}$ |
| `$\ce{SO4^2-}$`, `$\ce{(NH4)+}$` | $\ce{SO4^2-}$, $\ce{(NH4)+}$ |
| `$\ce{A + B ->[\Delta] C}$` | $\ce{A + B ->[\Delta] C}$ |
| `$K_c = \dfrac{[NH_3]^2}{[N_2]\cdot[H_2]^3}$` | $K_c = \dfrac{[NH_3]^2}{[N_2]\cdot[H_2]^3}$ |
| `$\boxed{2CO}$` · `$\cancel{2CO}$` | $\boxed{2CO}$ · $\cancel{2CO}$ |
| `$\overset{\checkmark}{2Cl_2}$` | $\overset{\checkmark}{2Cl_2}$ |
| `$\underbrace{\ce{HCl + NaOH}}_{\text{Main acid/base}}$` | $\underbrace{\ce{HCl + NaOH}}_{\text{Main acid/base}}$ |
| `$\therefore$` | $\therefore$ |

独立显示的方程用 `$$ … $$` 单独成行。

## 提示框 {#callout-boxes}

```markdown
!!! formula "Ideal Gas Law"
    $$PV = nRT$$
    $R = 0.08206\ \frac{L\cdot atm}{mol\cdot K}$
```

!!! formula "理想气体定律 (Ideal Gas Law)"
    $$PV = nRT$$
    $R = 0.08206\ \frac{L\cdot atm}{mol\cdot K}$

我标了 **“Memorize!”（必背！）** 的框内公式要加上 `memorize` 标记：

```markdown
!!! formula memorize "K꜀ of the reversed reaction"
    $$K_c(\text{REV}) = \frac{1}{K_c}$$
```

!!! formula memorize "逆反应的 K꜀"
    $$K_c(\text{REV}) = \frac{1}{K_c}$$

!!! warning "公式框是必需的"
    构建时会检查每个专题页面是否至少有一个 `!!! formula` 框。没有公式的页面（比如命名页）必须在
    front matter 里写上 `formulas: none`。这样可以保证公式页面完整。

其他提示框：

```markdown
!!! objective "Students will be able to"
    Define the state of equilibrium…

!!! memorize "Text to memorize"
    Things to memorize that aren't formulas.

!!! teacher "Ms. Boppana"
    "What you serve on your plate is how much you eat."

!!! ap "AP Favorite!"
    Peroxides: O is −1.

!!! example "Example"
    A worked problem…
```

!!! objective "学生能够"
    定义化学平衡 (equilibrium) 状态……

!!! teacher "Ms. Boppana"
    "What you serve on your plate is how much you eat."

!!! ap "AP 常考！"
    过氧化物 (peroxides)：O 为 −1。

把 `!!!` 换成 `???` 可以让提示框变成可折叠的（`???+` = 默认展开）。

## 定义列表 {#definition-lists}

笔记页面上的每个定义列表也会出现在[术语表](../glossary.md)里，并附有指回所在小节的链接，所以每个词汇术语
都要用定义列表来写。

```markdown
**System**
:   The area on which the study is done.

**Surroundings**
:   Anything in direct contact with the system.
```

**体系 (System)**
:   所研究的那部分区域。

**环境 (Surroundings)**
:   与体系直接接触的一切。

## ☆ 行、方框单词和分隔线 {#lines-boxed-words-and-dividers}

```markdown
Solids don't react! {.star}

Solids and liquids are <span class="boxed">NOT</span> included.

End of concentration {.divider}
```

固体不参与反应！ {.star}

固体和液体<span class="boxed">不</span>计入。

浓度部分结束 {.divider}

## 分栏、侧栏和 T 型图 {#columns-sidebars-and-t-charts}

```markdown
<div class="cols sidebar" markdown>
<div markdown>
Main notes…
</div>
<div markdown>
**Gas laws** (sidebar)

$PV = nRT$
</div>
</div>
```

<div class="cols sidebar" markdown>
<div markdown>
主要笔记在左边，就像笔记本页面的主体部分。
</div>
<div markdown>
**气体定律 (Gas laws)**

$PV = nRT$
</div>
</div>

可以用 `cols`（等宽分栏）、`cols ruled`（栏间有分隔线）或 `cols sidebar`。
**T 型图 (T-chart)**（比如强酸与弱酸的对比）：

```markdown
<div class="tchart" markdown>
<div markdown>
**Strong Acid**

- 100% ionization
</div>
<div markdown>
**Weak Acid**

- Partial ionization
</div>
</div>
```

<div class="tchart" markdown>
<div markdown>
**强酸 (Strong Acid)**

- 100% 电离
</div>
<div markdown>
**弱酸 (Weak Acid)**

- 部分电离
</div>
</div>

第一列是助记口诀关键字（如 **No / Ch / B I Cl / So**）的表格要放在
`<div class="mnemonic" markdown>` … `</div>` 里，让关键字母更醒目。

## 图表 {#diagrams}

烧杯、图表、RICE 表、路易斯结构 (Lewis structures) 等等：见
[图表参考](diagrams.md)。
