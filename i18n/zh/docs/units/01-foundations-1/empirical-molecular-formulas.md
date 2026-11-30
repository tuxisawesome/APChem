---
title: 实验式与分子式
unit: 1
description: 实验式与分子式的区别，n = 分子质量 ÷ 实验式质量，g → mol → 摩尔比的计算表及取整规则，一道氧化铁百分组成例题，以及未知 P & F 化合物例题。
sources:
  - {nb: "1", pages: "5-10"}
  - {nb: "class-notes", pages: "3-6"}
dates: ["8/26/26", "8/27/26"]
tags: [empirical formula, molecular formula, ideal gas law]
source_hash: ed67f9172b9e
---

!!! objective "学生能够"
    计算给定化合物的实验式和分子式，并能在另一道题中运用[理想气体方程](ideal-gas-equations.md)和道尔顿分压定律确定未知金属。

## 实验式与分子式 {#empirical-vs-molecular-formula}

一种化合物有两种化学式：一种是其原子的最简比，另一种是一个分子中原子的真实数目。

**实验式 (empirical formula)**
:   化合物中各元素最简单的摩尔比。例如 CH。

**分子式 (molecular formula)**
:   实验式的整数倍。例如 C₂H₂ 是 2 × CH。

要从一种化学式得到另一种，就看分子质量里能容纳多少个实验式单位：

!!! formula "由实验式求分子式"
    $$\text{分子式} = n(\text{实验式})$$

    其中

    $$n = \frac{\text{分子质量}}{\text{实验式质量}}$$

    $n$ 一定是整数。分子质量会在题目中给出。

如果题目没有直接给出分子质量，就先求出它，例如像下面的 P & F 例题那样使用[理想气体方程](ideal-gas-equations.md)。

!!! example "例题：由实验式 CH 求分子式"
    若实验式为 CH，分子质量为 26 g/mol，分子式是什么？

    | 实验式质量 | 分子质量 |
    |:-:|:-:|
    | $(\underset{\text{C}}{12.01} + \underset{\text{H}}{1.01})\ \text{g/mol} = 13.02\ \text{g/mol}$ | 26 g/mol |

    $$n = \frac{26\ \cancel{\text{g/mol}}}{13.02\ \cancel{\text{g/mol}}} \approx 2$$

    $\therefore$ 分子式：$(\ce{CH})_2 = \ce{C2H2}$

## 计算实验式 {#calculating-an-empirical-formula}

列一张表，每种元素占一行，从左往右依次计算：
元素百分比 → g → mol → 摩尔比 → 最终摩尔比。摩尔比一栏把每种元素的摩尔数除以**最小**的摩尔数，最后一栏再把这些数变成**整数**。

| | 元素 % | g | mol | 摩尔比 | 最终摩尔比（整数） |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **X** | | $\text{g}_X$ | $\text{mol}_X = \dfrac{\text{g}}{\text{摩尔质量}}$ | $\dfrac{\text{mol X}}{\text{最小 mol}} = \#$ | 整数 |
| **Y** | | $\text{g}_Y$ | $\text{mol}_Y = \dfrac{\text{g}}{\text{摩尔质量}}$ | $\dfrac{\text{mol Y}}{\text{最小 mol}} = \#$ | 整数 |

这些整数就是**实验式 (empirical formula, EF)** 的下标。把 EF 中各原子的原子质量相加，得到 **EF 质量**，求 $n$ 时要用到它。

如果题目给的是百分比，就假设有一个 **100 g 样品**：这样每种元素的百分数就是它的克数（40.0% C 变成 40.0 g C）。 {.star}

!!! formula "摩尔比（实验式）"
    $$\text{摩尔比} = \frac{\text{mol X}}{\text{最小 mol}} = \#$$

### 取整规则 {#rounding-rules}

化学式中的数字必须是整数。当摩尔比以下面这些小数结尾时，要把整个比例**相乘**，而不是四舍五入：

| 规则 | 得到的比例 | 乘以 | 计算 | 整数比 |
|---|:-:|:-:|:-:|:-:|
| **0.5 × 2 规则** | 1.5 : 1 | × 2 | $(1.5)\times2 : 1\times2$ | 3 : 2 |
| **0.33 × 3 规则** | 1.33 : 1 | × 3 | $(1.33)\times3 : 1\times3 = 3.99 : 3$ | 4 : 3 |
| **0.25 × 4 规则** | 1.25 : 1 | × 4 | $(1.25)\times4 : 1\times4 = 5.00 : 4$ | 5 : 4 |

比例中的**每一个**数都要乘，而不只是带小数的那个。 {.star}

其他小数照常四舍五入。

## 例题：由百分组成求氧化铁的实验式 {#worked-example-iron-oxide-from-percent-composition}

这道例题把整张表填满，其中有一个摩尔比需要用到 0.5 × 2 规则。

**题目：** 某种铁的氧化物按质量计含 69.94% Fe 和 30.06% O。求它的实验式。

假设有 100 g 样品，于是百分数变成克数：

| | 元素 % | g | mol | 摩尔比 | 最终摩尔比（整数） |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **Fe** | 69.94% | 69.94 g | $\dfrac{69.94\ \text{g}}{55.85\ \text{g/mol}} = 1.252\ \text{mol}$ | $\dfrac{1.252}{1.252} = 1$ | $1\times2 = 2$ |
| **O** | 30.06% | 30.06 g | $\dfrac{30.06\ \text{g}}{16.00\ \text{g/mol}} = 1.879\ \text{mol}$ | $\dfrac{1.879}{1.252} = 1.50$ | $1.5\times2 = 3$ |

O 的比值以 .5 结尾，所以用 **0.5 × 2 规则**把两个数都乘以 2。

$\therefore$ EF $= \ce{Fe2O3}$

$$\text{EF 质量} = 2(55.85) + 3(16.00) = 159.70\ \text{g/mol}$$

## 例题：未知 P & F 化合物 {#worked-example-unknown-p-f-compound}

这道题先用理想气体方程求摩尔质量，再用沉淀求实验式。

**题目：** 将一种由 P 和 F 组成的化合物加热，直到全部变成气体，在 77 °C、压强 97.3 mmHg 下体积为 378 cm³。将质量为 0.2324 g 的该气体用 $\ce{CaCl2}$ 处理并加热，直到所有的氟都转化为 $\ce{CaF2}$（0.2631 g）。求 $\ce{P_{x}F_{y}}$ 的化学式。

### 1. 化合物的摩尔质量 (PV = nRT) {#1-molar-mass-of-the-compound-pv-nrt}

先利用 $760\ \text{mmHg} = 1\ \text{atm}$ 和 $0\ {}^\circ\text{C} = 273.15\ \text{K}$，把已知量换算成 $R$ 的单位。

| 已知 | 换算后 | 变量 |
|---|---|:-:|
| 97.3 mmHg | 0.128 atm | $P$ |
| 77 °C | 350.15 K | $T$ |
| 378 cm³ | 0.378 L | $V$ |
| 0.2324 g $\ce{P_{x}F_{y}}$ | | 质量 |

再取 $R = 0.08206\ \dfrac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}$，由 $PV = nRT$ 解出 $n$：

$$\begin{aligned} \frac{PV}{RT} = n &= \frac{(0.128\ \text{atm})(0.378\ \text{L})}{(350.15\ \text{K})\left(0.08206\ \frac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}\right)} \\ &= \text{mol 化合物} = 0.00168\ \text{mol} \end{aligned}$$

摩尔质量就是每摩尔的克数：

$$\text{摩尔质量} = \frac{0.2324\ \text{g}}{0.00168\ \text{mol}} = \boxed{138.3\ \text{g/mol}}$$

### 2. F 的克数（由 CaF₂ 求） {#2-grams-of-f-from-caf2}

所有的氟最后都进入了 $\ce{CaF2}$，所以 $\ce{CaF2}$ 的质量能告诉我们化合物中有多少 F。

$$\ce{P_{x}F_{y} + CaCl2 -> CaF2}$$

已知 $\ce{CaF2} = 78.08\ \text{g/mol}$：

$$\frac{0.2631\ \text{g}}{78.08\ \text{g/mol}} = 0.003370\ \text{mol}\ \ce{CaF2}$$

$$0.003370\ \text{mol}\ \ce{CaF2}\cdot\frac{2\ \text{mol F}}{1\ \text{mol}\ \ce{CaF2}} = 0.006740\ \text{mol F}$$

$$0.006740\ \text{mol F}\cdot 19.00\ \text{g/mol} = 0.128\ \text{g F}$$

### 3. P 的克数 {#3-grams-of-p}

该化合物只含 P 和 F，所以剩下的质量就是磷。

| (P, F) 化合物 | F |
|---|---|
| 0.2324 g | 0.00674 mol F |
| 138.3 g/mol | 0.128 g F |

$$\text{g P} = 0.2324\ \text{g} - 0.128\ \text{g} = 0.1044\ \text{g P}$$

$$\frac{0.1044\ \text{g}}{30.97\ \text{g/mol}} = 0.00337\ \text{mol P}$$

### 4. 摩尔比与实验式 {#4-mole-ratio-and-empirical-formula}

把摩尔数相除，得到 F 与 P 之比：

$$\text{摩尔比：} \frac{\text{F}}{\text{P}} = \frac{0.00674}{0.00337} \approx \frac{2}{1}$$

$\therefore$ $2\text{F} = 1\text{P}$，所以实验式是 $\ce{PF2}$。

$$\text{实验式质量} = 30.97 + 2\cdot 19.00 = 68.97\ \text{g/mol}$$

### 5. 分子式 {#5-molecular-formula}

把第 1 步求出的摩尔质量与实验式质量比较：

$$n = \frac{138.3\ \text{g/mol}}{68.97\ \text{g/mol}} \approx 2$$

$\therefore$ 分子式 $= 2(\ce{PF2}) = \ce{P2F4}$
