---
title: 氧化数
unit: 2
description: 氢、氧和卤素的氧化数规则（#X = X 的氧化数）、例题、氧化与还原的对比，以及氧化剂／还原剂。
sources:
  - {nb: "1", pages: "23-27"}
  - {nb: "class-notes", pages: "21, 27"}
dates: ["9/10/26"]
tags: [redox, oxidation numbers, oxidation, reduction, oxidizing agent, reducing agent]
source_hash: 4043f06a13a6
---

!!! objective "学生能够"
    推导出给定化合物中某元素的氧化数，并能够配平氧化还原反应。

## 词汇 {#vocabulary}

这四个术语在每道氧化还原题中都会出现。

**氧化 (oxidation)**
:   失去 e⁻（也可以是失去 H 或得到 O）。

**还原 (reduction)**
:   得到 e⁻（也可以是得到 H 或失去 O）。

**氧化数 (oxidation #，oxidation number)**
:   化合物中一个原子所带的电荷。在本笔记中，**#X** 表示 X 的氧化数，所以 #Na 就是钠的氧化数。

**氧化还原反应 (redox reaction，oxidation-reduction reaction)**
:   一种物质被氧化、另一种物质被还原的反应。

这些概念是电化学 (electrochemistry) 的基础。 {.star}

AP 考试中必须使用量纲分析 (dimensional analysis)！ {.star}

## 规则 {#the-rules}

用以下四条规则就能算出化合物中任何元素的氧化数。

| 规则 | 内容 | 例子 |
|---|---|---|
| **规则 #1** | A 族元素的氧化数等于它们的电荷。 | $\ce{Na^{1+}}$ 和 $\ce{S^2-}$ |
| **规则 #2** | 以单质或分子形式存在的原子，氧化数为零。 | <span class="boxed">Ca</span> : 0 和 <span class="boxed">S</span> : 0 |
| **规则 #3** | 在中性化合物中，所有氧化数之和等于零。 | NaCl：$\#\text{Na} + \#\text{Cl} = 1 - 1 = 0$ |
| **规则 #4** | 在多原子离子中，所有氧化数之和等于该离子的电荷。 | $\ce{PO4^3-}$：$\#\text{P} + 4\cdot\#\text{O} = -3$ |

!!! formula "单质的氧化数"
    $$\#X = 0 \quad \text{（以单质或分子形式存在的原子）}$$

!!! formula "氧化数之和（中性化合物）"
    $$\sum \#X = 0$$

!!! formula "氧化数之和（多原子离子）"
    $$\sum \#X = \text{离子的电荷}$$

## 氢、氧和卤素 {#hydrogen-oxygen-and-halogens}

这些元素的氧化数会随着它们与什么成键、以及在化学式中的位置而改变。

### 氢 {#hydrogen}

!!! formula "氢的氧化数"
    | 情况 | #H | 例子 |
    |---|---|---|
    | 分子 ($\ce{H2}$) | 0 | — |
    | 原子 (H) | 0 | — |
    | 化合物中的第一个元素 | +1 | $\ce{H2SO4}$ |
    | 化合物中的第二个元素，称为**氢化物 (hydride)** | −1 | $\ce{NaH}$, $\ce{CaH2}$ |

### 氧 {#oxygen}

!!! formula "氧的氧化数"
    | 情况 | #O | 例子 |
    |---|---|---|
    | 分子 ($\ce{O2}$) | 0 | — |
    | 原子 (O) | 0 | — |
    | 氧化物 (oxide)，即符合离子化合物化学式规则的情况 | −2 | $\ce{Na+} + \ce{O^2-} = \ce{Na2O}$ |
    | 过氧化物 (peroxide)（$\ce{O2}$ = −2） | −1 | $\ce{Na2O2}$ |

!!! ap "AP 常考！"
    **过氧化物 (peroxides)** 违反离子化合物的规则：两个氧原子以 $[\ce{O-O}]^{2-} = \ce{(O2)^2-}$ 的形式结合在一起，所以每个 O 都是 −1。例如，$\ce{Na^{+1}} + \ce{(O2)^{-2}} = \ce{Na2O2}$。

### 卤素 {#halogens}

**卤素 (halogens)** 是 7A (17) 族元素，通常用 X 表示。

!!! formula "卤素的氧化数"
    | 情况 | #X | 例子 |
    |---|---|---|
    | 分子 ($\ce{X2}$) | 0 | — |
    | 原子 (X) | 0 | — |
    | 化合物中的第二个元素 | −1 | $\ce{Ca^2+} + \ce{Cl-} = \ce{CaCl2}$ |
    | 化合物中的第一个元素 | 某个需要推导的正电荷 | $\ce{Cl2O7}$（见下方例题） |

## 例题 {#worked-examples}

要推导氧化数，就令所有氧化数之和等于整体电荷（规则 #3 和 #4），然后求解。

!!! example "例题：求 Cl₂O₇ 中 Cl 的氧化数"
    $$
    \begin{aligned}
    2\cdot\#\text{Cl} + 7\cdot\#\text{O} &= 0\\
    2\cdot\#\text{Cl} + 7(-2) &= 0\\
    2\cdot\#\text{Cl} &= 14\\
    \#\text{Cl} &= +7
    \end{aligned}
    $$

!!! example "例题：求 K₂Cr₂O₇ 中 Cr 的氧化数"
    $$
    \begin{aligned}
    2\cdot\#\text{Cr} + 2\cdot\#\text{K} + 7\cdot\#\text{O} &= 0\\
    2\cdot\#\text{Cr} + 2(1) + 7(-2) &= 0\\
    2\cdot\#\text{Cr} &= 12\\
    \#\text{Cr} &= +6
    \end{aligned}
    $$

!!! example "例题：求 PO₄³⁻ 中 P 的氧化数"
    $$
    \begin{aligned}
    \#\text{P} + 4\cdot\#\text{O} &= -3\\
    \#\text{P} + 4(-2) &= -3\\
    \#\text{P} + (-8) &= -3\\
    \#\text{P} &= +5
    \end{aligned}
    $$

!!! example "例题：哪种化合物中 S 的氧化数最高？"
    取 #H = +1、#K = +1、#O = −2，并令每个化合物的氧化数之和等于零（规则 #3）。

    | 化合物 | 氧化数之和 | #S |
    |---|---|:-:|
    | $\ce{H2S}$ | $2(+1) + \#\text{S} = 0$ | −2 |
    | $\ce{SO2}$ | $\#\text{S} + 2(-2) = 0$ | +4 |
    | $\ce{K2SO4}$ | $2(+1) + \#\text{S} + 4(-2) = 0$ | **+6** |
    | $\ce{H2SO3}$ | $2(+1) + \#\text{S} + 3(-2) = 0$ | +4 |

    $\therefore$ $\ce{K2SO4}$ 中 S 的氧化数最高 (+6)。这也是 S 能达到的最高氧化数，因为硫（6A 族）只有 6 个价电子可以失去。

!!! example "例题：求 H₂O₂ 中 O 的氧化数"
    $$
    \begin{aligned}
    2\cdot\#\text{H} + 2\cdot\#\text{O} &= 0\\
    2(+1) + 2\cdot\#\text{O} &= 0\\
    \#\text{O} &= -1
    \end{aligned}
    $$

    $\ce{H2O2}$ 是过氧化氢（一种**过氧化物**），所以 O 是 −1，而不是 −2。它用在 [H₂O₂ + Fe²⁺ 氧化还原例题](balancing-redox.md#example-h2o2-fe2-in-acidic-medium)中。

## 氧化与还原 {#oxidation-vs-reduction}

氧化和还原是相反的过程。可以用氢、氧或电子来描述它们。

| | 氧化 | 还原 |
|---|---|---|
| **H** | 失去 H | 得到 H |
| **O** | 得到 O | 失去 O |
| ☆ **e⁻** | 失去 e⁻：(+) 电荷增加，(−) 电荷减少 | 得到 e⁻：(+) 电荷减少，(−) 电荷增加 |

AP 考试使用的是 e⁻ 这一行的定义。 {.star}

## 氧化剂与还原剂 {#oxidizing-reducing-agents}

每种"剂"都是按照它对另一种物质所起的作用来命名的。

**还原剂 (reducing agent，reducer)**
:   被**氧化**的化合物。

**氧化剂 (oxidizing agent，oxidizer)**
:   被**还原**的化合物。

!!! example "例题：求 Mn 的氧化数"
    $$
    \begin{array}{ccc}
    \ce{KMnO4} & \xrightarrow{\qquad\qquad} & \ce{MnO2}\\[6pt]
    1 + \#\text{Mn} + 4(-2) = 0 & & \#\text{Mn} + 2(-2) = 0\\
    -7 + \#\text{Mn} = 0 & & \#\text{Mn} = +4\\
    \#\text{Mn} = +7 & &
    \end{array}
    $$

    $\ce{Mn^7+}$ 被还原为 $\ce{Mn^4+}$，∴ $\ce{KMnO4}$ 是**氧化剂** (oxidizer)。反过来，$\ce{Mn^4+}$ 被氧化为 $\ce{Mn^7+}$ 时，∴ 它就是**还原剂** (reducer)。
