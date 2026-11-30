---
title: 配平氧化还原反应
unit: 2
description: 在酸性（和中性）介质中用半反应配平氧化还原反应（MnO₄⁻ + Fe²⁺ 和 H₂O₂ + Fe²⁺ 例题）、碱性介质中额外加 (OH)⁻ 的步骤，以及求 n = mol e⁻。
sources:
  - {nb: "1", pages: "28-31, 33"}
  - {nb: "class-notes", pages: "27"}
dates: ["9/11/26", "9/14/26", "9/16/26"]
tags: [redox, half reactions, balancing, acidic medium, basic medium]
source_hash: d57a28c42389
---

!!! objective "学生能够"
    在碱性介质中配平氧化还原反应。

!!! memorize "需要背的内容"
    **失去** e⁻ 被氧化，**得到** e⁻ 被还原

## 半反应 {#half-reactions}

配平氧化还原反应 (redox reaction) 的方法是：把它拆成两个**半反应 (half reactions)**（一个氧化、一个还原），分别配平，再把它们加回到一起。在这个过程中会求出 **n**，即转移电子的摩尔数。

!!! formula "n（转移电子的摩尔数）"
    $$n = \text{转移的 mol}\ e^-\ \text{数}$$
    把最终方程式框起来，并写上 n = e⁻ 的摩尔数。

## 步骤（酸性介质） {#steps-acidic-medium}

酸性介质和中性介质的配平方法相同。 {.star}

1. 把反应拆成两部分（氧化半反应和还原半反应）。
2. 配平除 O 和 H 以外的原子。
3. 加水来配平氧：$1\ \ce{H2O}$ 配平 $1\ \text{O}$。
4. 加 $\ce{H+}$ 来配平氢。
5. 加 $\ce{e-}$ 来配平电荷。
6. 乘以整数，使两边的 $\ce{e-}$ 数目相等。
    - 这样就得到了 n。在下面的例题中，n = 5 mol e⁻。
7. 把两个方程式相加，并约简系数比。
8. 求出总方程式（以及 n）。

配平时要加到**另一**侧。 {.star}

## 例题：酸性介质中的 MnO₄⁻ + Fe²⁺ {#example-mno4-fe2-in-acidic-medium}

$$\ce{MnO4- + Fe^2+ -> Fe^3+ + Mn^2+}$$

表中的每一行都对两个半反应各执行一个步骤。

| 步骤 | 氧化半电池反应 | 还原半电池反应 |
|---|---|---|
| 1 | $\ce{Fe^2+ -> Fe^3+}$ | $\ce{MnO4- -> Mn^2+}$ |
| 2 | $\ce{Fe^2+ -> Fe^3+}$ | $\ce{MnO4- -> Mn^2+}$ |
| 3 | $\ce{Fe^2+ -> Fe^3+}$ | $\ce{MnO4- -> Mn^2+ + 4H2O}$ |
| 4 | $\ce{Fe^2+ -> Fe^3+}$ | $\ce{8H+ + MnO4- -> Mn^2+ + 4H2O}$ |
| 5 | $\ce{Fe^2+ -> Fe^3+ + e-}$ | $\ce{5e- + 8H+ + MnO4- -> Mn^2+ + 4H2O}$ |
| 6 | $\ce{5Fe^2+ -> 5Fe^3+ + 5e-}$ | $\ce{5e- + 8H+ + MnO4- -> Mn^2+ + 4H2O}$ |
| | | **n = 5 mol e⁻** |

**第 7 步——把两个方程式相加。** 两边的 5e⁻ 相互抵消：

$$\ce{5Fe^2+} + \cancel{\ce{5e-}} + \ce{8H+ + MnO4-} \rightarrow \ce{5Fe^3+} + \cancel{\ce{5e-}} + \ce{Mn^2+ + 4H2O}$$

**第 8 步——总方程式**，连同 n 一起框起来：

!!! formula "氧化还原：MnO₄⁻ + Fe²⁺（酸性介质）"
    $$\boxed{\ce{5Fe^2+ + 8H+ + MnO4- -> 5Fe^3+ + Mn^2+ + 4H2O}} \qquad n = 5\ \text{mol}\ e^-$$

!!! abstract "总结"
    1. 把方程式分成氧化反应和还原反应。
    2. 配平其他原子（不是 O、H 的原子）。
    3. 加 $\ce{H2O}$ 来配平 O。
    4. 加 $\ce{H+}$ 来配平 H。
    5. 加 $\ce{e-}$ 来配平电荷。
    6. 乘以整数来配平 $\ce{e-}$。
    7. 把两个方程式相加，如有可能就约简比例。

    把最终方程式框起来，并写上 n = e⁻ 的摩尔数。

检查答案：两边的**原子**和总**电荷**都必须相同。在上面的例题中，左边的电荷是 $5(+2) + 8(+1) + (-1) = +17$，右边是 $5(+3) + (+2) = +17$。 {.star}

## 例题：酸性介质中的 H₂O₂ + Fe²⁺ {#example-h2o2-fe2-in-acidic-medium}

如果题目给出的是完整的分子方程式，先标出氧化数，看看什么被氧化、什么被还原。

$$\ce{H2}\overset{-1}{\ce{O2}} + \overset{+2}{\ce{Fe}}\ce{Cl2} \rightarrow \overset{+3}{\ce{Fe}}\ce{Cl3} + \ce{H2}\overset{-2}{\ce{O}}$$

| 元素 | 变化 | 发生了什么 | ∴ |
|---|---|---|---|
| Fe | +2 → +3 | 失去 e⁻：**被氧化** | $\ce{Fe^2+}$ 是还原剂 |
| O | −1 → −2（过氧化物 → 水） | 得到 e⁻：**被还原** | $\ce{H2O2}$ 是氧化剂 |

$\ce{Cl-}$ 是旁观离子，所以要配平的净离子方程式是：

$$\ce{H2O2 + Fe^2+ -> Fe^3+ + H2O}$$

| 步骤 | 氧化半电池反应 | 还原半电池反应 |
|---|---|---|
| 1 | $\ce{Fe^2+ -> Fe^3+}$ | $\ce{H2O2 -> H2O}$ |
| 2 | $\ce{Fe^2+ -> Fe^3+}$ | $\ce{H2O2 -> H2O}$ |
| 3 | $\ce{Fe^2+ -> Fe^3+}$ | $\ce{H2O2 -> 2H2O}$ |
| 4 | $\ce{Fe^2+ -> Fe^3+}$ | $\ce{2H+ + H2O2 -> 2H2O}$ |
| 5 | $\ce{Fe^2+ -> Fe^3+ + e-}$ | $\ce{2e- + 2H+ + H2O2 -> 2H2O}$ |
| 6 | $\ce{2Fe^2+ -> 2Fe^3+ + 2e-}$ | $\ce{2e- + 2H+ + H2O2 -> 2H2O}$ |
| | | **n = 2 mol e⁻** |

**第 7 步——把两个方程式相加。** 两边的 2e⁻ 相互抵消：

$$\ce{2Fe^2+} + \cancel{\ce{2e-}} + \ce{2H+ + H2O2} \rightarrow \ce{2Fe^3+} + \cancel{\ce{2e-}} + \ce{2H2O}$$

**第 8 步——总方程式**，连同 n 一起框起来：

!!! formula "氧化还原：H₂O₂ + Fe²⁺（酸性介质）"
    $$\boxed{\ce{2Fe^2+ + 2H+ + H2O2 -> 2Fe^3+ + 2H2O}} \qquad n = 2\ \text{mol}\ e^-$$

电荷检查：左边是 $2(+2) + 2(+1) = +6$，右边是 $2(+3) = +6$。

## 碱性介质 {#basic-medium}

先按酸性介质配平反应，然后多做一个**额外步骤**：有几个 $\ce{H+}$，就在两边各加上相同数目 (#) 的 $\ce{(OH)-}$。每一对 $\ce{H+}$ 和 $\ce{(OH)-}$ 都变成水。

!!! formula "碱性介质：H⁺ + (OH)⁻ → H₂O"
    $$\ce{H+ + (OH)- -> H2O}$$

!!! example "例题：碱性介质中的 Br⁻ + MnO₄⁻"
    从在酸性介质中配平好的方程式开始，在两边各加上 $2\ce{(OH)-}$：

    $$\ce{Br-} + \ce{2MnO4-} + \underset{+\,2\ce{(OH)-}}{\ce{2H+}} \rightarrow \ce{BrO3-} + \ce{2MnO2} + \underset{+\,2\ce{(OH)-}}{\ce{H2O}}$$

    $\ce{2H+}$ 和 $2\ce{(OH)-}$ 结合成 $\ce{2H2O}$：

    $$\ce{Br-} + \ce{2MnO4-} + \ce{2H2O} \rightarrow \ce{BrO3-} + \ce{2MnO2} + \ce{H2O} + \ce{2(OH)-}$$

    消去两边都有的 $\ce{H2O}$，然后把最终方程式连同 n 一起框起来：

    $$\boxed{\ce{Br- + 2MnO4- + H2O -> BrO3- + 2MnO2 + 2(OH)-}} \qquad n = 6\ \text{mol}\ e^-$$
