---
title: 吉布斯自由能
unit: 5
description: 吉布斯自由能 (G = H − T·S)、用 ΔG°RXN = ΔH°RXN − T·ΔS°RXN 判断自发性、非标准条件下的 ΔGRXN，以及 ΔG°RXN 与 Q 和 K 的关系。
sources:
  - {nb: "1", pages: "96-98"}
  - {nb: "class-notes", pages: "110-112"}
dates: ["11/18/26"]
tags: [Gibbs free energy, ΔG, spontaneous, entropy, enthalpy, equilibrium constant, reaction quotient, non-standard conditions, reaction isotherm]
source_hash: 77758be7840f
---

## 吉布斯自由能 (G) {#gibbs-free-energy-g}

许多化学、物理和生物过程都是**在恒温恒压条件下**发生的。在这种情况下，用另一个热力学量——吉布斯自由能
(Gibbs free energy)——来讨论自发性更有用，实际上也更方便。

**吉布斯自由能 (Gibbs free energy)** ($G$)
:   热力学量 $G = H - T\cdot S$（焓减去绝对温度乘以熵），用来判断一个在恒温恒压下进行的过程是否自发。

!!! formula "吉布斯自由能"
    $$G = H - T\cdot S$$

    $H$ = 体系的焓，$S$ = 体系的熵，$T$ = 绝对温度 (K)。

对于在恒温下进行的过程，自由能的变化可以用焓变和熵变来表示：

!!! formula "吉布斯自由能方程"
    $$\Delta G^{\circ}_{RXN} = \underbrace{\Delta H^{\circ}_{RXN}}_{\text{在 } 25^{\circ}C} - \underbrace{T}_{\text{任意温度}}\cdot\underbrace{\Delta S^{\circ}_{RXN}}_{\text{在 } 25^{\circ}C}$$

    所有量都在 1 atm（标准条件）下。$T$ 可以是任意温度，不一定是 25 °C。$\Delta S^{\circ}_{RXN}$ 的单位
    通常是 $\frac{J}{K}$，而 $\Delta H^{\circ}_{RXN}$ 的单位是 $kJ$：要换算其中一个，使单位一致。

$\Delta G^{\circ}_{RXN}$ 也可以直接由生成物和反应物的自由能求出，每一项都要乘以它的系数：

!!! formula "由生成物和反应物求 ΔG°RXN"
    $$\Delta G^{\circ}_{RXN} = \Sigma G^{\circ}_{P} - \Sigma G^{\circ}_{R}$$

## ΔG°RXN 与第二定律 {#grxn-and-the-2nd-law}

吉布斯自由能方程可以变形为：

$$\Delta G^{\circ}_{RXN} = -T \cdot \left(\frac{-\Delta H^{\circ}_{RXN}}{T} + \Delta S^{\circ}_{RXN}\right)$$

对于在恒压下进行的过程，
$\Delta S_{surrounding} = \dfrac{-\Delta H^{\circ}_{RXN}}{T}$（[环境的熵](spontaneity-entropy.md#second-law-of-thermodynamics)），
所以 $\Delta G^{\circ}_{RXN} = -T\cdot(\Delta S_{surrounding} + \Delta S^{\circ}_{RXN})$。因此：

!!! formula "ΔG°RXN 与宇宙的熵"
    $$\Delta G^{\circ}_{RXN} = -T \cdot \Delta S^{\circ}_{universe}$$

所以 $\Delta G^{\circ}_{RXN}$ 的符号总是与 $\Delta S^{\circ}_{universe}$ 相反，
[第二定律](spontaneity-entropy.md#second-law-of-thermodynamics)也就变成了关于 $\Delta G^{\circ}_{RXN}$ 的规则：

!!! formula "自发性：ΔS°universe 与 ΔG°RXN"
    | $\Delta S^{\circ}_{universe}$ | $\Delta G^{\circ}_{RXN}$ | 该反应…… |
    |:-:|:-:|---|
    | $> 0$ | $< 0$ | 自发 |
    | $< 0$ | $> 0$ | 不自发 |
    | $= 0$ | $= 0$ | 处于平衡 |

所有反应都在趋向一个稳定状态。第二定律的一个等价表述是：
**在恒定 $T$ 和 $P$ 下进行的自发过程中，体系的自由能持续减小。当体系达到平衡时，它的自由能最小。**

## 非标准条件下的 ΔGRXN {#grxn-for-non-standard-conditions}

**非标准 (non-standard)** 条件指压强或浓度不是标准值：

$$P \neq 1\ atm \qquad\qquad [\ ] \neq 1M$$

**反应等温式 (reaction isotherm)**（范特霍夫等温式, van 't Hoff isotherm）
:   方程 $\Delta G_{RXN} = \Delta G^{\circ}_{RXN} + RT\cdot\ln(Q_p)$，它给出反应在非标准条件下的自由能变化。

!!! formula memorize "反应等温式：非标准条件下的 ΔGRXN"
    $$\Delta G_{RXN} = \Delta G^{\circ}_{RXN} + RT\cdot\ln(Q_p)$$

    这里也可以用 $Q_c$。$R$ = 气体常数（$8.314\ J\cdot K^{-1}\cdot mol^{-1}$），$T$ = 绝对温度 (K)。

$Q_p$ 是反应商 (reaction quotient)，由当时反应混合物中反应物和生成物的分压求出：

!!! formula "复习：Qp"
    $$Q_p = \frac{(P_1)^{coeff}\cdot(P_2)^{coeff}}{(R_1)^{coeff}\cdot(R_2)^{coeff}}$$

    $P_1, P_2$ = 生成物，$R_1, R_2$ = 反应物，每一项都以其系数为指数。

用**当前**的量来计算 $Q$：气体用分压，溶液用物质的量浓度
（[反应商](../03-equilibrium/reaction-quotient.md#reaction-quotient-q)）。

- 反应正向进行时，$Q_p$ **增大**。
- 反应逆向进行（从右向左）时，$Q_p$ **减小**。
- 当 $Q_p$ 等于平衡常数 $K$ 时，反应达到平衡。

## ΔG°RXN 与 K {#grxn-and-k}

第二定律指出，当 $\Delta G_{RXN} = 0$ 时，反应达到平衡。因此在化学平衡时：

$$0 = \Delta G^{\circ}_{RXN} + RT\cdot\ln(K) \qquad\text{或}\qquad \ln(K) = -\frac{\Delta G^{\circ}_{RXN}}{RT}$$

!!! formula "平衡时：ΔG°RXN 与 K"
    $$\Delta G^{\circ}_{RXN} = -RT\cdot\ln(K) \qquad\text{或}\qquad K = e^{-\frac{\Delta G^{\circ}_{RXN}}{RT}}$$

各数值的对应关系：

| $\Delta G^{\circ}_{RXN}$ | $K$ | 在标准条件下…… |
|:-:|:-:|---|
| $< 0$（负） | $K > 1$ | 自发：平衡时强烈有利于**生成物** |
| $> 0$（正） | $K < 1$ | 非自发：平衡时有利于**反应物** |
| $= 0$ | $K = 1$（正好为一） | 处于平衡 |

## 把 ΔGRXN、Q 和 K 放在一起 {#grxn-q-and-k-together}

$$
\begin{aligned}
\Delta G_{RXN} &= \Delta G^{\circ}_{RXN} + RT\cdot\ln(Q_p) \\
\text{回忆：} \Delta G^{\circ}_{RXN} &= -RT\cdot\ln(K) \\
\text{因此，} \Delta G_{RXN} &= -RT\cdot\ln(K) + RT\cdot\ln(Q_p)
\end{aligned}
$$

!!! formula "由 Q 和 K 求 ΔGRXN"
    $$\Delta G_{RXN} = RT\cdot\ln\left(\frac{Q_p}{K}\right)$$

| $\dfrac{Q_p}{K}$ | $\ln\left(\dfrac{Q_p}{K}\right)$ | $\Delta G_{RXN}$ | 该反应…… |
|:-:|:-:|:-:|---|
| $< 1$（即 $Q_p < K$） | $< 0$ | $< 0$ | 正向自发 |
| $> 1$（即 $Q_p > K$） | $> 0$ | $> 0$ | 正向非自发，即逆向自发 |
| $= 1$（即 $Q_p = K$） | $0$ | $0$ | 已达到平衡：生成物和反应物都处于各自的平衡浓度 |

这与[比较 Q 和 K](../03-equilibrium/reaction-quotient.md#comparing-q-and-k-three-cases)时的三种情况相同：
$\Delta G_{RXN}$ 解释了反应*为什么*会向平衡移动。

热力学部分结束 {.divider}
