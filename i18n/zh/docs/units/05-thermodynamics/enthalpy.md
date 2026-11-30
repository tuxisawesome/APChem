---
title: 焓
unit: 5
description: 焓 (H) 与 ΔH = qₚ、摩尔焓、标准反应焓，以及计算 ΔH°rxn 的两种方法——盖斯定律和标准生成焓 (ΔH°f)。
sources:
  - {nb: "1", pages: "88-92"}
dates: ["11/11/26", "11/12/26"]
tags: [enthalpy, ΔH, molar enthalpy, heat of reaction, Hess's law, enthalpy of formation, standard state]
source_hash: 2ba7c84200db
---

!!! objective "学生能够"
    - 定义焓 ($H$) 以及计算 $\Delta H^{\circ}_{rxn}$ 的方法。

## 焓 (H) {#enthalpy-h}

焓是化学家对压强保持不变时反应热的称呼。

**焓 (enthalpy)** ($H$)
:   反应在恒压下（例如 **1 atm** 的压强下）的热 ($q$)。

在恒压下测得的热 ($q_p$) 就是该反应的**焓变 (enthalpy change)**：

!!! formula "焓变 = 恒压下的热"
    $$\Delta H = q_p \qquad (P = 1\ \text{atm})$$

[咖啡杯量热计](calorimetry.md#two-types-of-calorimeter)是敞口的，与空气相通，所以它测得的热是在恒压下的：
它测量的就是 $\Delta H$。

## 摩尔焓 {#molar-enthalpy}

**摩尔焓 (molar enthalpy)**
:   **一摩尔**物质的焓（单位为 $\dfrac{kJ}{mol}$）。

## 标准反应焓 {#standard-enthalpy-of-reaction}

反应的焓变等于**生成物**的焓减去**反应物**的焓，即标准反应焓 (standard enthalpy of reaction)：

!!! formula "标准反应焓 (ΔH°rxn)"
    $$\Delta H^{\circ}_{rxn} = \Sigma H^{\circ}_{P} - \Sigma H^{\circ}_{R}$$

| 符号 | 含义 |
|:-:|---|
| $\Delta$ | 变化 |
| ${}^{\circ}$ | 在标准条件下 (1 atm) |
| $H$ | 焓 |
| $P$ | “生成物”（通常写作 P） |
| $R$ | “反应物”（通常写作 R） |

计算 $\Delta H^{\circ}_{rxn}$ 有两种方法：盖斯定律 (Hess's law) 和标准生成焓 (standard enthalpy of
formation)。（第三种方法要用到[键焓](bond-enthalpy.md)。）

## 方法 1：盖斯定律 {#method-1-hesss-law}

如果目标反应可以由**其他反应相加**得到，那么它的 $\Delta H$ 就是这些反应的 $\Delta H$ 之和。这就是
**盖斯定律 (Hess's law)**。把每个已知反应改写到与总反应吻合，同时对它的 $\Delta H$ 做相同的处理：

!!! formula "盖斯定律：处理 ΔH"
    | 对反应的改动 | $\Delta H$ 的变化 |
    |---|---|
    | 翻转（逆反应） | $\Delta H_{rev} = -\Delta H$ |
    | 乘以 $n$ | $n\cdot\Delta H$ |
    | 反应相加 | $\Delta H_{overall} = \Delta H_1 + \Delta H_2 + \cdots$ |

反应相加后，在两边都出现的物质就是**中间体 (intermediate)**：它在一步中生成、又在下一步中被消耗，所以可以约去。
这些步骤和组合平衡常数时用的一样，只不过 $K$ 值是相乘，而 $\Delta H$ 值是相加
（[处理 K](../03-equilibrium/manipulating-k.md#k-vs-h-the-same-moves-different-math)）。

!!! example "例题：2S + 3O₂ → 2SO₃ 的 ΔH°"
    考虑以下反应：

    $$
    \def\arraystretch{1.45}\begin{array}{lr}
    \text{i.}\ \ \ce{S(s) + O2(g) -> SO2(g)} & \qquad \Delta H^{\circ} = -297\ \text{kJ}\\
    \text{ii.}\ \ce{2SO3(g) -> 2SO2(g) + O2(g)} & \qquad \Delta H^{\circ} = 198\ \text{kJ}
    \end{array}
    $$

    计算总反应的 $\Delta H^{\circ}$：

    $$\ce{2S(s) + 3O2(g) -> 2SO3(g)}$$

    **(i) × 2**，因为总反应左边有 2 个 S：

    $$\ce{2S(s) + 2O2(g) -> 2SO2(g)} \qquad \Delta H^{\circ} = -297\cdot 2\ \text{kJ} = -594\ \text{kJ}$$

    **(ii) 翻转**，因为总反应右边是 $\ce{2SO3}$：

    $$\ce{2SO2(g) + O2(g) -> 2SO3(g)} \qquad \Delta H^{\circ} = -(198\ \text{kJ}) = -198\ \text{kJ}$$

    **相加。** $\ce{2SO2(g)}$ 是中间体，所以约去：

    $$
    \def\arraystretch{1.45}\begin{array}{lr}
    \ce{2S(s) + 2O2(g)} \longrightarrow \cancel{\ce{2SO2(g)}} & \qquad -594\ \text{kJ}\\
    +\ \cancel{\ce{2SO2(g)}} + \ce{O2(g)} \longrightarrow \ce{2SO3(g)} & \qquad -198\ \text{kJ}\\ \hline
    \ce{2S(s) + 3O2(g) -> 2SO3(g)} & \qquad \Delta H^{\circ} = -594 + (-198)\ \text{kJ}
    \end{array}
    $$

    $$\therefore\ \boxed{\Delta H^{\circ} = -792\ \text{kJ}}$$

## 方法 2：标准生成焓 {#method-2-standard-enthalpy-of-formation}

**标准生成焓 (standard enthalpy of formation)** 用符号 $\Delta H_f^{\circ}$ 表示。

上标 ${}^{\circ}$ 表示**标准条件 (standard conditions)**。和以往一样，标准条件指压强 $P = 1\ \text{atm}$
（数据表中列出的是 25 °C，即 298 K 时的值）。

**标准生成焓 (standard enthalpy of formation)** ($\Delta H_f^{\circ}$)
:   在标准条件下，由处于**稳定标准状态**的单质生成**一摩尔**化合物时的焓变。

对于本身已经处于稳定状态的单质，“生成”过程根本没有任何变化。
因此，处于稳定状态的单质的 $\Delta H_f^{\circ}$ 为**零**。

!!! formula "处于标准状态的单质的 ΔH°f"
    $$\Delta H_f^{\circ}\ (\text{处于稳定标准状态的单质}) = 0$$

!!! memorize "标准状态 (standard state)——必背！"
    要特别注意下面这些元素，它们的标准状态是：

    --8<-- "standard-states.md"

要求 $\Delta H^{\circ}_{rxn}$，把各生成物的 $\Delta H_f^{\circ}$ 相加，再减去各反应物的
$\Delta H_f^{\circ}$，每一项都要乘以它的系数：

!!! formula "由生成焓求 ΔH°rxn"
    $$\Delta H^{\circ}_{rxn} = \Sigma\, n\,\Delta H^{\circ}_{f}(P) - \Sigma\, m\,\Delta H^{\circ}_{f}(R)$$

    $n$、$m$ = 配平方程式中生成物和反应物的系数。

!!! example "例题：石墨 → 金刚石"
    已知石墨和金刚石在 298 K 时的以下数据：

    $$
    \begin{aligned}
    \Delta H_f^{\circ}\ \ce{CO2}\ (\text{由石墨生成}) &= -94.05\ \tfrac{kcal}{mol}\\
    \Delta H_f^{\circ}\ \ce{CO2}\ (\text{由金刚石生成}) &= -94.50\ \tfrac{kcal}{mol}
    \end{aligned}
    $$

    考虑在 298 K、1 atm 下的变化 $\ce{C(graphite) -> C(diamond)}$。石墨转化为金刚石的
    $\Delta H^{\circ}$ 是多少？

    根据数据**写出方程式**：

    $$
    \def\arraystretch{1.45}\begin{array}{lr}
    \text{i.}\ \ \ce{C(graphite) + O2(g) -> CO2(g)} & \qquad \Delta H^{\circ} = -94.05\ \tfrac{kcal}{mol}\\
    \text{ii.}\ \ce{C(diamond) + O2(g) -> CO2(g)} & \qquad \Delta H^{\circ} = -94.50\ \tfrac{kcal}{mol}
    \end{array}
    $$

    **主方程式：** $\ce{C(graphite) -> C(diamond)}$

    **盖斯定律：** 保留 (i)，翻转 (ii)，这样金刚石就成为生成物。$\ce{O2}$ 和 $\ce{CO2}$ 约去：

    $$
    \def\arraystretch{1.45}\begin{array}{lr}
    \ce{C(graphite)} + \cancel{\ce{O2(g)}} \longrightarrow \cancel{\ce{CO2(g)}} & \qquad -94.05\ \tfrac{kcal}{mol}\\
    +\ \cancel{\ce{CO2(g)}} \longrightarrow \ce{C(diamond)} + \cancel{\ce{O2(g)}} & \qquad -\left(-94.50\ \tfrac{kcal}{mol}\right) = 94.50\ \tfrac{kcal}{mol}\\ \hline
    \ce{C(graphite) -> C(diamond)} & \qquad \Delta H^{\circ} = -94.05 + 94.50\ \tfrac{kcal}{mol}
    \end{array}
    $$

    $$\therefore\ \boxed{\Delta H^{\circ} = +0.45\ \tfrac{kcal}{mol}}\ \ (\approx +1.9\ \tfrac{kJ}{mol})$$

    $\Delta H^{\circ}$ 为正，所以石墨转化为金刚石是[吸热的](thermochemistry-basics.md#endothermic-vs-exothermic)：
    金刚石的焓比石墨略高一些。
