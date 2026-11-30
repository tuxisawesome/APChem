---
title: 化学计量
unit: 1
description: 化学计量的解题步骤：从摩尔比到限量反应物/过量反应物、理论产量和产率，以 NaOH + CaCl₂ 为例逐步演算；另有阿伏伽德罗常数、"每 1 mol 限量反应物"的简便算法，以及从摩尔数或分子数出发的例题。
sources:
  - {nb: "1", pages: "1-4"}
  - {nb: "class-notes", pages: "1-2, 22, 24-25"}
dates: ["8/25/26"]
tags: [stoichiometry, limiting reagent, percent yield]
source_hash: 76dcbc48199d
---

**化学计量 (stoichiometry)** 利用配平的化学方程式，把反应物和生成物的量联系起来。每道题都按照同一串步骤来做。

## 步骤 {#steps}

1. 先写出完全**配平的化学方程式**。
2. 从系数读出**摩尔比 (mole ratio)**。
3. 用化学式把**克数换算成摩尔数**。
4. 判断：
    - **限量反应物 (limiting reagent, LR)**
    - **过量反应物 (excess reagent, ER)**
    - **理论产量 (theoretical yield)**（由 LR 决定）
5. 计算**产率 (% yield)**。

每道限量反应物的题目都问同样的四样东西：**LR、ER、TY、%Y**。 {.star}

!!! formula "克数换算为摩尔数"
    $$\frac{\text{g}}{\text{摩尔质量}} = \text{摩尔数}$$

    变形后可换算回克数：$\text{g} = \text{摩尔数}\cdot(\text{摩尔质量})$。

!!! formula "产率"
    $$\frac{[\text{实际产量}]\cdot 100\%}{[\text{理论产量}]} = \%\ \text{产率}$$

## 换算链 {#conversion-chain}

克数、摩尔数和粒子数都是对同一种物质计数的不同方式。**摩尔比**是从一种物质通往另一种物质的唯一桥梁，所以每道题都要经过摩尔数。

!!! formula "化学计量换算链"
    $$\text{g A} \xrightarrow{\ \div\ \text{摩尔质量}\ } \text{mol A} \xrightarrow{\ \text{摩尔比}\ } \text{mol B} \xrightarrow{\ \times\ \text{摩尔质量}\ } \text{g B}$$

    如果题目给的是**分子数**（或原子数），先用阿伏伽德罗常数把它换算成摩尔数。

!!! formula "阿伏伽德罗常数"
    $$1\ \text{mol} = 6.02\cdot10^{23}\ \text{个粒子（分子、原子或离子）}$$

    $$\text{mol} = \frac{\#\ \text{分子}}{6.02\cdot10^{23}\ \text{分子/mol}}$$

## 关键术语 {#key-terms}

**限量反应物 (limiting reagent, LR)**
:   最先被耗尽的反应物。限量反应物决定理论产量。

**过量反应物 (excess reagent, ER)**
:   反应结束后还有剩余摩尔数的反应物。

**理论产量 (theoretical yield)**
:   由 LR 计算出的生成物的量。之所以叫"理论"产量，是因为它不是在实验室里实际测得的。

**实际产量 (actual yield)**
:   真正得到的生成物的量，例如 NaOH + CaCl₂ 例题 b) 小题中的 8.56 g NaCl。

紧盯 LR：一旦确定了 LR，所有生成物的量（理论产量）都由 LR 的摩尔数和摩尔比算出。 {.star}

## 例题：NaOH + CaCl₂ {#worked-example-naoh-cacl2}

**题目：** 8 g NaOH 与 10 g CaCl₂ 反应。Ca(OH)₂ 的理论产量是多少克？

$$\ce{NaOH + CaCl2 -> Ca(OH)2 + NaCl}$$

### 1. 配平方程式 {#1-balance-the-equation}

配平要放在第一步，因为摩尔比来自系数。

$$\ce{2NaOH + CaCl2 -> Ca(OH)2 + 2NaCl}$$

配平后的方程式给出**摩尔比**：

- 每 1 mol $\ce{CaCl2}$ 需要 2 mol $\ce{NaOH}$。
- 该反应生成 1 mol $\ce{Ca(OH)2}$ 和 2 mol $\ce{NaCl}$。

### 2. 克数换算为摩尔数 {#2-convert-grams-to-moles}

用 $\dfrac{\text{g}}{\text{摩尔质量}} = \text{摩尔数}$ 把每种反应物的质量换算成摩尔数。

| | $\ce{NaOH}$ | $\ce{CaCl2}$ |
|---|---|---|
| **摩尔质量** | $22.99 + 16.00 + 1.01 = 40.00\ \text{g/mol}$ | $40.078 + 35.45\cdot 2 = 110.98\ \text{g/mol}$ |
| **克数** | $8\ \text{g}$ | $10\ \text{g}$ |
| **摩尔数** | $\dfrac{8\ \text{g}}{40\ \text{g/mol}} = 0.2\ \text{mol}$ | $\dfrac{10\ \text{g}}{110.98\ \text{g/mol}} = 0.09\ \text{mol}$ |

### 3. 摩尔比 {#3-mole-ratio}

把两个摩尔数都除以较小的那个，再与方程式中的 2 : 1 比例比较。

<div class="cols sidebar" markdown>
<div markdown>
$$\frac{0.2}{0.09} : \frac{0.09}{0.09} \;\Longrightarrow\; \underset{\ce{NaOH}}{2.\dot{2}} : \underset{\ce{CaCl2}}{1}$$

由于比例是 $\ce{2NaOH} : \ce{1CaCl2}$，每 1 mol $\ce{CaCl2}$ 需要 2 mol $\ce{NaOH}$。

$\therefore$ $\ce{CaCl2}$ 是限量反应物 (LR)。
</div>
<div markdown>
氢氧化钠过量：只用掉 $2 \times 0.09 = 0.18$ mol（每 1 mol $\ce{CaCl2}$ 用 2 mol），剩下 $0.02$ mol。

$\therefore$ 它是过量反应物 (ER)。
</div>
</div>

### 4. 理论产量 {#4-theoretical-yield}

限量反应物（0.09 mol）决定理论产量。通过摩尔比可以确定生成 $2\cdot 0.09$ mol（0.18 mol）$\ce{NaCl}$。各物质的量写在对应物质下方：

| | $\ce{2NaOH}$ $+$ | $\ce{CaCl2}$ $\rightarrow$ | $\ce{Ca(OH)2}$ $+$ | $\ce{2NaCl}$ |
|---|:-:|:-:|:-:|:-:|
| **已知** | 8 g | 10 g | ? g | |
| | ↓ (**ER**) | ↓ (**LR**) | | |
| **mol** | 0.2 mol | 0.09 mol $\xrightarrow[\text{1:1 比例}]{}$ | 0.09 mol | 0.18 mol<br>（1:2 比例） |
| | | | ↓ $\times 74.10\ \text{g/mol}$ | ↓ $\times 58.44\ \text{g/mol}$ |
| **质量** | | | 6.669 g | 10.519 g |

0.2 mol $\ce{NaOH}$（ER）分成参加反应的部分和剩余的部分：

| 用掉 | 剩余 |
|:-:|:-:|
| $0.09 \times 2 = 0.18\ \text{mol}$ | $0.02\ \text{mol}$ |

$\therefore$ $\ce{Ca(OH)2}$ 的理论产量 = 6.669 g（$\ce{NaCl}$ 的理论产量 = 10.519 g ≈ 10.52 g）。

### b) 产率 {#b-yield}

**b)** 一名学生制得 8.56 g $\ce{NaCl}$。产率是多少？

学生制得的 8.56 g 是**实际产量**，10.52 g 是第 4 步算出的理论产量。

$$\%\ \text{产率} = \frac{8.56\ \cancel{\text{g}}\cdot 100\%}{10.52\ \cancel{\text{g}}} = 81.37\%$$

## 简便算法："标准式"（每 1 mol LR） {#shortcut-the-standard-per-1-mol-of-lr}

把每个系数都除以 LR 的系数，就把方程式改写成**每 1 mol LR** 的形式。这时其他每个系数就是 LR 摩尔数要乘的那个数。

!!! formula "标准式（每 1 mol LR 的方程式）"
    $$\text{mol X} = \frac{\text{X 的系数}}{\text{LR 的系数}}\cdot \text{mol LR}$$

例如，$\ce{4Ga + 3O2 -> 2Ga2O3}$ 除以 3（$\ce{O2}$ 的系数）后变为
$\tfrac{4}{3}\ \text{mol Ga} + 1\ \text{mol}\ \ce{O2} \rightarrow \tfrac{2}{3}\ \text{mol}\ \ce{Ga2O3}$。
下面的 Ga 例题就用到了它。

## 更多例题 {#more-worked-examples}

题目给的是摩尔数或分子数而不是克数时，步骤完全一样。

!!! example "例题：从摩尔数出发的 NaOH + CaCl₂"
    **题目：** 0.25 mol NaOH 与 0.07 mol $\ce{CaCl2}$ 反应。求 LR、ER，以及 NaCl 的理论产量（克）。

    $$\ce{2NaOH + 1CaCl2 -> 1Ca(OH)2 + 2NaCl}$$

    **LR 与 ER。** 0.07 mol $\ce{CaCl2}$ 需要 $0.07\ \text{mol}\cdot 2 = 0.14\ \text{mol NaOH}$，而我们有 0.25 mol，所以 NaOH 有剩余。

    $\therefore$ $\ce{CaCl2}$ 是 LR，NaOH 是 ER。

    | NaOH (ER) | 用掉（需要） | 剩余 |
    |:-:|:-:|:-:|
    | 0.25 mol | 0.14 mol | $0.25\ \text{mol} - 0.14\ \text{mol} = 0.11\ \text{mol}$ |

    **理论产量。** 紧盯 LR（0.07 mol $\ce{CaCl2}$）：

    | 生成物 | 摩尔比 | TY (mol) | TY (g) |
    |---|:-:|:-:|:-:|
    | $\ce{Ca(OH)2}$ | 1 : 1 | 0.07 mol | $0.07\ \text{mol}\cdot 74.10\ \text{g/mol} = 5.19\ \text{g}$ |
    | $\ce{NaCl}$ | 1 : 2 | $0.07\ \text{mol}\cdot 2 = 0.14\ \text{mol}$ | $0.14\ \text{mol}\cdot 58.44\ \text{g/mol} = 8.18\ \text{g}$ |

    **b)** 如果实际制得 12.5 g NaCl，产率是多少？

    $$\%\ \text{产率} = \frac{12.5\ \cancel{\text{g}}\cdot 100\%}{8.18\ \cancel{\text{g}}} = 152.81\%$$

    产率**超过 100%** 是一个危险信号：反应生成的产物不可能比 LR 允许的还多。这通常说明产物还是湿的或不纯，或者称量出了错。

!!! example "例题：4Ga + 3O₂ → 2Ga₂O₃（使用标准式）"
    **题目：** 0.5 mol Ga 与 0.20 mol $\ce{O2}$ 反应。生成多少摩尔 $\ce{Ga2O3}$？剩下多少 Ga？

    $$\ce{4Ga + 3O2 -> 2Ga2O3}$$

    **标准式（每 1 mol $\ce{O2}$）：**
    $\tfrac{4}{3}\ \text{mol Ga} + 1\ \text{mol}\ \ce{O2} \rightarrow \tfrac{2}{3}\ \text{mol}\ \ce{Ga2O3}$

    **LR 与 ER。** 0.20 mol $\ce{O2}$ 全部反应需要
    $\tfrac{4}{3}\cdot 0.20\ \text{mol} = 0.267\ \text{mol Ga}$。我们有 0.5 mol Ga。

    $\therefore$ $\ce{O2}$ 是 LR，Ga 是 ER。

    **生成的产物：**

    $$\ce{Ga2O3}:\quad \frac{2}{3}\cdot 0.20\ \text{mol} = \boxed{0.133\ \text{mol}\ \ce{Ga2O3}\ \text{生成}}$$

    | Ga (ER) | 用掉 | 剩余 |
    |:-:|:-:|:-:|
    | 0.5 mol | 0.267 mol | $0.5\ \text{mol} - 0.267\ \text{mol} = 0.233\ \text{mol}$ |

!!! example "例题：从分子数出发的 H₂ + Cl₂"
    **题目：** $2.0\cdot10^{23}$ 个 $\ce{H2}$ 分子与过量 $\ce{Cl2}$ 反应。生成多少克 HCl？

    $$\underset{\text{过量}}{\ce{1Cl2}} + \underset{\text{LR}}{\ce{1H2}} \rightarrow \ce{2HCl}$$

    **分子数 → mol**（阿伏伽德罗常数）：

    $$2.0\cdot10^{23}\ \cancel{\text{分子}}\ \ce{H2}\cdot\frac{1\ \text{mol}\ \ce{H2}}{6.02\cdot10^{23}\ \cancel{\text{分子}}} = 0.332\ \text{mol}\ \ce{H2}$$

    **摩尔比**（$1\ \text{mol}\ \ce{H2} \rightarrow 2\ \text{mol HCl}$）：

    $$0.332\ \text{mol}\ \ce{H2} \rightarrow 2\cdot 0.332\ \text{mol HCl} = \boxed{0.664\ \text{mol HCl}}$$

    **mol → g：**

    $$0.664\ \cancel{\text{mol HCl}}\cdot\frac{36.5\ \text{g}}{1\ \cancel{\text{mol HCl}}} = \boxed{24.2\ \text{g HCl}}$$
