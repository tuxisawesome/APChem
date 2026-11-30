---
title: pH、Kw、Ka 与 Kb
unit: 4
description: 水的自耦电离（Kw）、pH 标度、pH/pOH、弱与强（单箭头与双箭头），以及 Ka、Kb、pKa 和 pKb 如何衡量酸和碱的强弱——附常见弱酸的强弱排序表。
sources:
  - {nb: "1", pages: "62-66"}
  - {nb: "class-notes", pages: "75"}
dates: ["10/8/26", "10/9/26"]
tags: [pH, pOH, Kw, Ka, Kb, pKa, weak acids, strong acids]
source_hash: cee863040f4e
---

## 水与 Kw {#water-and-kw}

水由两种离子组成：$\ce{H+}$ 和 $\ce{OH-}$。总有极少量的水会分解成这两种离子——这就是
**水的自耦电离 (auto-ionization of water)**。下面两个方程式是同一个反应的两种写法：

$$\ce{H2O <=>[$K_w$] H+ + OH-}$$

$$\underset{\substack{\text{H}^+\text{ 给体}\\ =\text{ 酸}}}{\ce{HOH}} + \underset{\substack{\text{H}^+\text{ 接受体}\\ =\text{ 碱}}}{\ce{HOH}} \ce{<=>[$K_w$]} \ce{OH-} + \underset{\text{水合氢离子}}{\ce{H3O+}}$$

**$K_w$** 是水的 **离子积常数 (ionization product constant)**。

!!! formula "水的离子积（Kw）"
    $$\begin{aligned} K_w &= [\ce{OH-}][\ce{H+}] \\ K_w \text{ 于 } 25\,^\circ\text{C} &= 1\cdot10^{-14} \end{aligned}$$

!!! formula "由 Kw 求 [H⁺] 和 [OH⁻]"
    $$[\ce{H+}] = \frac{K_w}{[\ce{OH-}]} \qquad [\ce{OH-}] = \frac{K_w}{[\ce{H+}]}$$

$\ce{H+}$ 与 $\ce{OH-}$ 的相对多少决定了溶液的类型：

| 溶液 | 条件 |
|---|---|
| **中性 (neutral)** | $[\ce{H+}] = [\ce{OH-}] = 1\cdot10^{-7}\,\text{M}$ |
| **酸性 (acidic)** | $[\ce{H+}] > [\ce{OH-}]$ |
| **碱性 (basic)** | $[\ce{OH-}] > [\ce{H+}]$ |

## pH 标度 {#the-ph-scale}

**pH 标度 (pH scale)** 衡量溶液的酸碱程度。它的范围是 0 到 14，
**7 = 中性**；离 7 越远，酸或碱就越强。

```phscale
markers:
  - {pH: 2, label: "pH 2"}
  - {pH: 5, label: "pH 5"}
  - {pH: 8, label: "pH 8"}
  - {pH: 12, label: "pH 12"}
caption: pH 2 的酸性比 pH 5 强；pH 12 的碱性比 pH 8 强。
```

<div class="cols ruled" markdown>
<div markdown>

!!! formula "pH"
    $$\begin{aligned} \text{pH} &= -\log([\ce{H+}]) \\ [\ce{H+}] &= 10^{-\text{pH}} \\ \text{pH} &= 14 - \text{pOH} \end{aligned}$$

</div>
<div markdown>

!!! formula "pOH"
    $$\begin{aligned} \text{pOH} &= -\log([\ce{OH-}]) \\ [\ce{OH-}] &= 10^{-\text{pOH}} \\ \text{pOH} &= 14 - \text{pH} \end{aligned}$$

</div>
</div>

!!! formula memorize "pH + pOH"
    $$\text{pH} + \text{pOH} = 14$$

## 弱与强：单箭头还是双箭头 {#weak-vs-strong-single-or-double-arrow}

**弱酸和弱碱的电离程度不是 100%！** {.star}

弱酸 (weak acid) 和弱碱 (weak base) 用“$\rightleftharpoons$”，因为正反应和逆反应都在进行。
这决定了题目的解法：

| 箭头 | 用于 | 对计算的意义 |
|---|---|---|
| “$\rightarrow$”单箭头 | **强** 酸和强碱 | 化学计量 (stoichiometry) |
| “$\rightleftharpoons$”双箭头 | **弱** 酸和弱碱 | 必须用 **RICE 表** → $K_a$、$K_b$ |

- 开始解题前，**一定要先判断酸是弱酸还是强酸**。
- **双箭头意味着必须用 RICE 表**。
- 求 $\ce{H+}$ 时用 $K_a$；求 $\ce{OH-}$ 时用 $K_b$。

### Ka 和 Kb 表达式 {#ka-and-kb-expressions}

笔记中，**WA** = 弱酸，**WB** = 弱碱（完整的标记列表见[计算 pH](calculating-ph.md)）。

!!! formula "酸电离常数（Ka）"
    以弱酸 $\ce{HF}$ 为例：

    $$\overset{\text{WA}}{\ce{HF}} \ce{<=> H+ + F-} \qquad K_a = \frac{[\ce{H+}][\ce{F-}]}{[\ce{HF}]}$$

!!! formula "碱电离常数（Kb）"
    以弱碱 $\ce{NH3}$ 为例：

    $$\overset{\text{WB}}{\ce{NH3}} \ce{<=> NH4+ + OH-} \qquad K_b = \frac{[\ce{NH4+}][\ce{OH-}]}{[\ce{NH3}]}$$

弱酸的解题路线总是：弱酸 → RICE 表 → $K_a$ / $K_b$。

!!! example "例题：强酸——2 L 中的 0.1 M HCl"
    强酸完全电离，所以用单箭头：

    $$\ce{1HCl -> 1H+ + 1Cl-}$$

    $$0.1\,\text{M}\cdot2\,\text{L} = 0.2\ \text{mol HCl} \;\Longrightarrow\; 0.2\ \text{mol } \ce{H+}$$

    $$\frac{0.2\ \text{mol } \ce{H+}}{2\ \text{L}} = 0.1\,\text{M } \ce{H+} = [\ce{H+}] \qquad \text{pH} = 1$$

### 由文字写方程式（生活技能） {#equations-from-words-life-skill}

即使其中一种组分是强的，也要 **强的部分用单箭头**、**弱的部分用双箭头**。
把反应拆成两步：

!!! example "例题：稀硫酸与甲胺反应"
    ① **化学计量步**——强酸完全反应：

    $$\overset{\text{SA}}{\ce{H2SO4}} + \overset{\text{WB}}{\ce{2CH3NH2}} \ce{->[stoic step]} \ce{2CH3NH3+ + SO4^2-}$$

    ② **平衡步**——产物是弱酸，所以需要 RICE 表：

    $$\overset{\text{WA}}{\ce{CH3NH3+}} \ce{<=>[RICE]} \ce{CH3NH2 + H+}$$

## 由 Ka 和 Kb 判断强弱 {#strength-from-ka-and-kb}

$K_a$ 和 $K_b$ 的数值能告诉你酸或碱有多强或多弱。

- **$K_a$ 越大，酸越强。** 例如，$K_a = 2.5\cdot10^{-4}$ 的酸比 $K_a = 2.5\cdot10^{-8}$ 的酸
  **更强**。
- $K_b$ 也一样：$K_b$ 越大，碱越强。

!!! formula memorize "Ka · Kb"
    $$K_a \cdot K_b = 1\cdot10^{-14}$$
    （对于 25 °C 下的共轭酸碱对，$K_a\cdot K_b = K_w$）

!!! formula "pKa 和 pKb"
    $$\text{p}K_a = -\log(K_a) \qquad \text{p}K_b = -\log(K_b)$$

$K_a$ 越小，$\text{p}K_a$ 就越大。

!!! teacher "Ms. Boppana"
    "If Ka is larger in value, pKa is smaller."

!!! formula memorize "pKa + pKb"
    $$\text{p}K_a + \text{p}K_b = 14$$
    **14 是神奇数字。**

### 比较弱酸 {#comparing-weak-acids}

$K_a$ 也叫 **酸解离常数 (acid dissociation constant)**：它衡量 **解离程度 (extent of
dissociation)**——即有多少酸分解成 $\ce{H+}$ 和它的阴离子。按 $K_a$ 给酸排序，
就是按强弱给它们排序。

| 弱酸 | $K_a$ | $\text{p}K_a$ |
|---|---|---|
| $\ce{HClO2}$ | $1.2\cdot10^{-2}$ | 1.92 |
| $\ce{HF}$ | $7.2\cdot10^{-4}$ | 3.14 |
| $\ce{HClO}$ | $3.5\cdot10^{-8}$ | 7.46 |
| $\ce{HCN}$ | $6.2\cdot10^{-10}$ | 9.21 |

$$\text{强弱 } (K_a):\quad \ce{HClO2} > \ce{HF} > \ce{HClO} > \ce{HCN}$$

最强的酸 $K_a$ **最大**、$\text{p}K_a$ **最小**。 {.star}

### 复习：强酸与强碱 {#reminder-strong-acids-and-bases}

--8<-- "strong-acids-bases.md"
