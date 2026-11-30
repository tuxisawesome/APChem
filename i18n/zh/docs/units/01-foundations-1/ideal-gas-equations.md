---
title: 理想气体方程
unit: 1
description: 理想气体方程的三种形式、R 与单位换算，以及排水集气时用到的道尔顿分压定律（附密度例题和未知金属例题）。
sources:
  - {nb: "1", pages: "5-6"}
  - {nb: "class-notes", pages: "3, 7"}
dates: ["8/26/26"]
tags: [gases, ideal gas law, Dalton's law]
source_hash: a540d5b196ce
---

!!! objective "学生能够"
    计算给定化合物的实验式和分子式，并能在另一道题中运用理想气体方程和道尔顿分压定律确定未知金属。

## 词汇 {#vocabulary}

**理想气体方程 (ideal gas equations)**
:   $PV = nRT$ 的三种形式，把气体的压强、体积、温度和物质的量联系起来。

**分压 (partial pressure)**
:   混合气体中的某一种气体单独占据整个容器时所具有的压强。

**道尔顿分压定律 (Dalton's law of partial pressures)**
:   所有分压之和等于总压强。

**[实验式 (empirical formula)](empirical-molecular-formulas.md)**
:   化合物中各元素最简单的摩尔比。

**[分子式 (molecular formula)](empirical-molecular-formulas.md)**
:   实验式的整数倍。

## 理想气体方程：3 种形式 {#ideal-gas-equations-3-types}

理想气体方程 (ideal gas equation) 有三种形式。根据题目给出的条件选用：**摩尔数**、**质量 / 摩尔质量**，或**密度**。

理想气体方程只适用于气体！
{.star}

!!! formula "理想气体方程——摩尔数 (n)"
    $$PV = nRT$$

    已知或要求**摩尔数**时使用（$n$ = 气体的摩尔数）。

!!! formula "理想气体方程——质量 (m) 与摩尔质量 (M)"
    $$PV = \frac{mRT}{M}$$

    与**质量** $m$（单位 g）和**摩尔质量** $M$（单位 g/mol）一起使用。

!!! formula "理想气体方程——密度 (D)"
    $$PM = DRT$$

    与**密度** $D$（单位 g/L）一起使用（$M$ = 摩尔质量，单位 g/mol）。

!!! formula "气体常数 R"
    $$R = 0.08206\ \frac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}$$

    常取近似值 $0.0821\ \frac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}$。

    | 符号 | 含义 | 单位 |
    |:-:|---|---|
    | $P$ | 压强 | atm |
    | $V$ | 体积 | L |
    | $T$ | 温度 | 开尔文 (K) |
    | $n$ | 物质的量 | mol |

## 单位换算 {#conversions}

由于 $R$ 使用 atm、L 和 K，要先把每个已知量换算成这些单位。

!!! formula "气体单位换算（atm、L、K）"
    | 物理量 | 换算关系 |
    |---|---|
    | 压强 | $1\ \text{atm} = 760\ \text{mmHg} = 760\ \text{torr} = 101.3\ \text{kPa} = 101300\ \text{Pa}$ |
    | 体积 | $1000\ \text{mL} = 1000\ \text{cc} = 1\ \text{L}$（$1\ \text{mL} = 1\ \text{cc} = 1\ \text{cm}^3$） |
    | 温度 | $T = 273.15 + {}^\circ\text{C}$ |

用 $PV = nRT$ 完整解题的例子（求未知气体的摩尔质量）见
[未知 P & F 化合物](empirical-molecular-formulas.md#worked-example-unknown-p-f-compound)。

!!! example "例题：由密度求摩尔质量 (PM = DRT)"
    **题目：** 某气体在 0 °C、1.00 atm 下的密度为 1.25 g/L。求它的摩尔质量。

    | 已知 | 换算后 | 变量 |
    |---|---|:-:|
    | 1.25 g/L | 1.25 g/L | $D$ |
    | 0 °C | 273.15 K | $T$ |
    | 1.00 atm | 1.00 atm | $P$ |

    由 $PM = DRT$ 解出 $M$：

    $$M = \frac{DRT}{P} = \frac{(1.25\ \frac{\text{g}}{\text{L}})\left(0.08206\ \frac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}\right)(273.15\ \text{K})}{1.00\ \text{atm}} = 28.0\ \text{g/mol}$$

    $\therefore$ 该气体可能是 $\ce{N2}$（28.02 g/mol）。

## 道尔顿分压定律 {#daltons-law-of-partial-pressures}

在混合气体中，每种气体各自产生自己的**分压 (partial pressure)**，所有分压之和就是总压强。这一点在排水集气时很重要，因为容器里最后同时装着所收集的气体和水蒸气。

```apparatus
parts:
  - {type: gas-collection, id: g}
labels:
  - {text: 气体, to: g.tube, side: top}
  - {text: "由于气体是用排水法收集的，\n我们同时收集到了想要的气体\n和水蒸气。", to: g.gas, side: right, arrow: true}
  - {text: H2O, to: g.water, side: right}
caption: 排水法收集气体
```

!!! formula "道尔顿分压定律"
    $$P_{total} = P_{gas} + P_{water}$$

    所有分压之和等于总压强。对于用排水法收集的气体，$P_{gas} = P_{total} - P_{water}$。

### 求未知金属 {#finding-an-unknown-metal}

把道尔顿分压定律和 $PV = nRT$ 结合起来，就能根据金属产生的氢气确定是哪种金属。先减去水蒸气的压强，再只用该气体自身的压强计算。

!!! example "例题：由排水法收集的 H₂ 确定未知金属"
    **题目：** 0.240 g 未知金属 M 与过量 HCl 反应：
    $\ce{M + 2HCl -> MCl2 + H2}$。在 25 °C 下用排水法收集 $\ce{H2}$。收集到的气体体积为 0.250 L，总压强为 758 mmHg。25 °C 时水的蒸气压为 23.8 mmHg。确定该金属。

    **1. $\ce{H2}$ 的分压**（道尔顿分压定律）

    $$P_{\ce{H2}} = P_{total} - P_{water} = 758\ \text{mmHg} - 23.8\ \text{mmHg} = 734.2\ \text{mmHg}$$

    $$734.2\ \cancel{\text{mmHg}}\cdot\frac{1\ \text{atm}}{760\ \cancel{\text{mmHg}}} = 0.9661\ \text{atm}$$

    **2. $\ce{H2}$ 的摩尔数**（$T = 273.15 + 25 = 298.15\ \text{K}$）

    $$n = \frac{PV}{RT} = \frac{(0.9661\ \text{atm})(0.250\ \text{L})}{\left(0.08206\ \frac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}\right)(298.15\ \text{K})} = 0.009872\ \text{mol}\ \ce{H2}$$

    **3. 金属的摩尔数**（1 mol M : 1 mol $\ce{H2}$）

    $$0.009872\ \text{mol}\ \ce{H2}\cdot\frac{1\ \text{mol M}}{1\ \text{mol}\ \ce{H2}} = 0.009872\ \text{mol M}$$

    **4. 金属的摩尔质量**

    $$\text{摩尔质量} = \frac{0.240\ \text{g}}{0.009872\ \text{mol}} = 24.3\ \text{g/mol}$$

    $\therefore$ 该金属是**镁** (Mg, 24.31 g/mol)。
