---
title: 燃烧分析
unit: 1
description: 根据含碳化合物燃烧时生成的 CO₂ 和 H₂O 的克数推导其实验式和分子式，附 C/H/O 和 C/H/N 化合物例题。
sources:
  - {nb: "1", pages: "11-12"}
  - {nb: "class-notes", pages: "4, 6, 20"}
dates: ["8/28/26"]
tags: [combustion analysis, empirical formula, molecular formula]
source_hash: 57d8ea22e3fa
---

!!! objective "学生能够"
    根据化合物燃烧所提供的数据推导出其实验式和分子式。

## 词汇 {#vocabulary}

**燃烧反应 (combustion reaction)**
:   含碳化合物在加热条件下与 $\ce{O2}$ 反应，生成 $\ce{CO2}$ 和 $\ce{H2O}$。

**[实验式 / 分子式 (empirical formula / molecular formula)](empirical-molecular-formulas.md)**
:   各元素最简单的摩尔比，以及它的整数倍——即真实分子的组成。

## 燃烧反应 {#combustion-reaction}

含碳化合物燃烧时，它所有的碳都进入 $\ce{CO2}$，所有的氢都进入 $\ce{H2O}$。

!!! formula "燃烧反应"
    $$\text{烃 } (\ce{CH4}) + \ce{O2 ->[][\Delta] CO2 + H2O}$$

    反应物可以是**烃 (hydrocarbon)**（如 $\ce{CH4}$），**也可以**是含 N、O 或其他元素的含碳化合物。$\Delta$ 表示加热。

从生成物倒推出化合物的化学式，叫做**燃烧分析 (combustion analysis)**。这类题目通常是这样的：

| 通常已知 | 通常要求 |
|---|---|
| 化合物的克数 | 分子式 |
| $\ce{CO2}$ 的克数 | 实验式 |
| $\ce{H2O}$ 的克数 | |

## 解题步骤 {#steps-to-solve}

逐一求出每种元素的质量和摩尔数，再把摩尔数转化为化学式。

### 1) 碳：看 CO₂ {#1-carbon-look-at-co2}

$\ce{CO2}$ 中的碳全部来自反应物，而每个 $\ce{CO2}$ 含一个 C（1:1 比例）。

!!! formula "燃烧分析——碳（由 CO₂ 求）"
    $$\text{g}_{\ce{CO2}} \rightarrow \text{mol}_{\ce{CO2}} \xrightarrow[\text{1:1 比例}]{} \text{mol C} \rightarrow \text{g 碳}$$

### 2) 氢：看 H₂O {#2-hydrogen-look-at-h2o}

$\ce{H2O}$ 中的氢全部来自反应物，而每个 $\ce{H2O}$ 含两个 H（1:2 比例）。

!!! formula "燃烧分析——氢（由 H₂O 求）"
    $$\text{g}_{\ce{H2O}} \rightarrow \text{mol}_{\ce{H2O}} \xrightarrow[\text{1:2 比例}]{} \text{mol H} \rightarrow \text{g 氢}$$

### 3) 氧：用差减法 {#3-oxygen-by-difference}

如果化合物含有 C、H 和 O，那么减去碳和氢之后剩下的质量就是氧。

!!! formula "燃烧分析——氧（差减法）"
    $$\underset{(\text{C, H, O})}{\text{g}_{\text{化合物}}} - [\text{g 碳} + \text{g 氢}] = \text{g 氧} \rightarrow \text{mol O}$$

### 4) 摩尔比 {#4-mole-ratio}

把每种元素的摩尔数写成比例：

$$\begin{array}{ccccc} \text{C} & : & \text{H} & : & \text{O} \\ \text{mol C} & : & \text{mol H} & : & \text{mol O} \end{array}$$

三个数都除以最小的摩尔数
{.star}

得到的就是**实验式 (empirical formula)**。再由它算出**实验式质量 (empirical formula mass)**。如果某个比值是 1.5、1.33 或 1.25，要用[取整规则](empirical-molecular-formulas.md#rounding-rules)，而不是直接四舍五入。

### 5) 分子式 {#5-molecular-formula}

用化合物的摩尔质量把实验式放大为分子式 (molecular formula)。

!!! formula "燃烧分析——分子式"
    $$n = \frac{\text{摩尔质量}}{\text{实验式质量}}$$

    $$\text{分子式} = n(\text{实验式})$$

## 例题 {#worked-examples}

第一道例题用到全部五个步骤；第二道是一道简短的选择题，只能求出碳和氢。

!!! example "例题：一种含 C、H、O 的化合物"
    **题目：** 一份 0.3003 g 含 C、H 和 O 的化合物样品燃烧后生成 0.4401 g $\ce{CO2}$ 和 0.1802 g $\ce{H2O}$。该化合物的摩尔质量为 60.05 g/mol。求其实验式和分子式。

    | 已知 | |
    |---|---|
    | 化合物的克数 | 0.3003 g |
    | $\ce{CO2}$ 的克数 | 0.4401 g |
    | $\ce{H2O}$ 的克数 | 0.1802 g |
    | 摩尔质量 | 60.05 g/mol |

    **1) 碳（由 $\ce{CO2}$ 求，1 : 1 比例）**

    $$0.4401\ \cancel{\text{g}\ \ce{CO2}}\cdot\frac{1\ \cancel{\text{mol}\ \ce{CO2}}}{44.01\ \cancel{\text{g}\ \ce{CO2}}}\cdot\frac{1\ \text{mol C}}{1\ \cancel{\text{mol}\ \ce{CO2}}} = 0.01000\ \text{mol C}$$

    $$0.01000\ \text{mol C}\cdot 12.01\ \text{g/mol} = 0.1201\ \text{g 碳}$$

    **2) 氢（由 $\ce{H2O}$ 求，1 : 2 比例）**

    $$0.1802\ \cancel{\text{g}\ \ce{H2O}}\cdot\frac{1\ \cancel{\text{mol}\ \ce{H2O}}}{18.02\ \cancel{\text{g}\ \ce{H2O}}}\cdot\frac{2\ \text{mol H}}{1\ \cancel{\text{mol}\ \ce{H2O}}} = 0.02000\ \text{mol H}$$

    $$0.02000\ \text{mol H}\cdot 1.01\ \text{g/mol} = 0.0202\ \text{g 氢}$$

    **3) 氧（差减法）**

    $$0.3003\ \text{g} - [0.1201\ \text{g} + 0.0202\ \text{g}] = 0.1600\ \text{g 氧}$$

    $$\frac{0.1600\ \text{g}}{16.00\ \text{g/mol}} = 0.01000\ \text{mol O}$$

    **4) 摩尔比**（三个数都除以最小值 0.01000 mol）

    $$\begin{array}{ccccc} \text{C} & : & \text{H} & : & \text{O} \\ \dfrac{0.01000}{0.01000} & : & \dfrac{0.02000}{0.01000} & : & \dfrac{0.01000}{0.01000} \\ 1 & : & 2 & : & 1 \end{array}$$

    实验式 $= \ce{CH2O}$，实验式质量 $= 12.01 + 2(1.01) + 16.00 = 30.03\ \text{g/mol}$

    **5) 分子式**

    $$n = \frac{60.05\ \text{g/mol}}{30.03\ \text{g/mol}} = 2$$

    $\therefore$ 分子式 $= 2(\ce{CH2O}) = \ce{C2H4O2}$（乙酸，$\ce{CH3COOH}$）

!!! example "例题：哪个化学式符合？（一种含 C、H 和 N 的化合物）"
    **题目：** 一种由 C、H 和 N 组成的化合物燃烧后生成 44 g $\ce{CO2}$ 和 45 g $\ce{H2O}$。哪个选项是该化合物？

    $$44\ \cancel{\text{g}\ \ce{CO2}}\cdot\frac{1\ \cancel{\text{mol}\ \ce{CO2}}}{44.01\ \cancel{\text{g}\ \ce{CO2}}}\cdot\frac{1\ \text{mol C}}{1\ \cancel{\text{mol}\ \ce{CO2}}} = 1\ \text{mol C}$$

    $$45\ \cancel{\text{g}\ \ce{H2O}}\cdot\frac{1\ \cancel{\text{mol}\ \ce{H2O}}}{18.016\ \cancel{\text{g}\ \ce{H2O}}}\cdot\frac{2\ \text{mol H}}{1\ \cancel{\text{mol}\ \ce{H2O}}} = 5\ \text{mol H}$$

    摩尔比 C : H = 1 : 5，所以该化合物含有 $\ce{CH5}$。氮不会出现在 $\ce{CO2}$ 或 $\ce{H2O}$ 中，所以选 C : H = 1 : 5 且含 N 的选项：

    $\therefore$ $\boxed{\ce{CH5N}}$，即甲胺 $\ce{CH3NH2}$（见[含氮碱与氨](../02-foundations-2/nitrogen-bases-ammonia.md#amines)）。
