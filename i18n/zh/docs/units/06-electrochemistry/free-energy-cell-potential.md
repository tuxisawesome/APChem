---
title: 自由能与电池电势
unit: 6
description: ΔG°、K 与 E°cell 之间的关系——用法拉第常数表示的 ΔG° = −nFE°cell、非标准条件下的能斯特方程，以及平衡时的 E°cell = (0.0592 V/n)·log K。
sources:
  - {nb: "1", pages: "114-115"}
dates: ["12/10/26"]
tags: [electrochemistry, Gibbs free energy, cell potential, Faraday's constant, Nernst equation, equilibrium constant, non-standard conditions]
source_hash: 3fbbc85f5571
---

## 电池电势与自由能 {#cell-potential-and-free-energy}

$E^{\circ}_{cell}$、$\Delta G^{\circ}$ 和 $K$ 是回答同一个问题的三种方式：*这个反应有多想向正方向进行？*
原电池通过推动电子穿过导线，把这种"意愿"变成电功，它最多能做的功就是自由能变化：

$$\Delta G^{\circ} = w_{max}$$

电功 = 电荷 × 电压。把电荷 $q$ 移过电势差 $E^{\circ}_{cell}$，就对环境做了 $q\cdot E^{\circ}_{cell}$ 的功，
所以体系的自由能减少了这么多——负号就是这样来的。

| 物理量 | 数值 |
|---|---|
| $q$ = 1 个 e⁻ 的电荷 | $1.602\cdot10^{-19}\ \dfrac{C}{e^-}$ |
| 1 mol e⁻ 的电荷 | $96485\ \dfrac{C}{mol\ e^-}$ = $F$，法拉第常数 |
| $n$ mol e⁻ 的电荷 | $nF$ |

!!! formula memorize "法拉第常数"
    $$F = 96485\ \frac{C}{mol\ e^-}$$

    1 mol 电子的电荷：$(6.022\cdot10^{23}\ e^-)\cdot(1.602\cdot10^{-19}\ \frac{C}{e^-})$。

**法拉第常数 (Faraday's constant)** ($F$)
:   一摩尔电子的电荷，$96485\ \frac{C}{mol\ e^-}$。

!!! formula memorize "自由能与电池电势"
    $$\Delta G^{\circ} = -nFE^{\circ}_{cell}$$

    $n$ = 配平的氧化还原反应中转移的电子的物质的量 (mol e⁻)，$F = 96485\ \frac{C}{mol\ e^-}$，
    $E^{\circ}_{cell}$ 的单位是 V（$1\ V = 1\ \frac{J}{C}$），所以 $\Delta G^{\circ}$ 的单位是 J。

由于有负号，$E^{\circ}_{cell}$ 为正总是意味着 $\Delta G^{\circ}$ 为负。 {.star}

| $E^{\circ}_{cell}$ | $\Delta G^{\circ}$ | $K$ | 反应… | 电池 |
|:-:|:-:|:-:|---|---|
| $> 0$ | $< 0$ | $> 1$ | 自发 | [原电池（伏打电池）](galvanic-cells.md) |
| $< 0$ | $> 0$ | $< 1$ | 非自发 | [电解池](electrolysis.md) |
| $= 0$ | $= 0$ | $= 1$ | 处于平衡 | |

!!! example "例题：Zn/Cu 电池的 ΔG°"
    $\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$，$E^{\circ}_{cell} = +1.10\ V$；转移 2 个 e⁻，所以 $n = 2\ mol\ e^-$。

    $$
    \begin{aligned}
    \Delta G^{\circ} &= -nFE^{\circ}_{cell} \\
    &= -(2\ mol\ e^-)\cdot\left(96485\ \frac{C}{mol\ e^-}\right)\cdot\left(1.10\ \frac{J}{C}\right) \\
    &= -212267\ J \\
    &= \boxed{-212\ kJ}
    \end{aligned}
    $$

    ∴ $\Delta G^{\circ} < 0$：自发，与原电池的预期一致。

这和[吉布斯自由能](../05-thermodynamics/gibbs-free-energy.md#grxn-and-k)中的
$\Delta G^{\circ}_{RXN} = -RT\cdot\ln(K)$ 联系在一起。

## 能斯特方程 {#nernst-equation}

**能斯特方程 (Nernst equation)** 给出非标准条件下（$P \neq 1\ atm$，$[\ ] \neq 1M$）的电池电势。它来自
[反应等温式](../05-thermodynamics/gibbs-free-energy.md#grxn-for-non-standard-conditions)
$\Delta G = \Delta G^{\circ} + RT\cdot\ln(Q)$，再代入 $\Delta G = -nFE_{cell}$：

$$-nFE_{cell} = -nFE^{\circ}_{cell} + RT\cdot\ln(Q)$$

每一项都除以 $-nF$：

!!! formula memorize "能斯特方程"
    $$E_{cell} = E^{\circ}_{cell} - \frac{RT\cdot\ln(Q)}{nF}$$

    $R = 8.314\ \frac{J}{mol\cdot K}$，$T = 298\ K$，$F = 96485\ \frac{C}{mol\ e^-}$，$n$ = 转移的 mol e⁻，
    $Q$ = 反应商。

**能斯特方程 (Nernst equation)**
:   方程 $E_{cell} = E^{\circ}_{cell} - \frac{RT\cdot\ln(Q)}{nF}$，给出非标准条件下（压强不是 1 atm、浓度不是 1 M）的电池电势。

在 $T = 298\ K$ 时，把常数与 $\ln(Q) = 2.303\cdot\log(Q)$ 合并：

$$\frac{RT}{F}\cdot2.303 = \frac{\left(8.314\ \frac{J}{mol\cdot K}\right)\cdot(298\ K)}{96485\ \frac{C}{mol}}\cdot2.303 = 0.0592\ V$$

!!! formula "298 K 时的能斯特方程"
    $$E_{cell} = E^{\circ}_{cell} - \frac{0.0592\ V\cdot\log(Q)}{n}$$

这个方程在不同情况下告诉我们：

| 条件 | $\log(Q)$ | $E_{cell}$ 与 $E^{\circ}_{cell}$ 相比 |
|---|:-:|---|
| 标准条件（$Q = 1$） | $0$ | 相等 |
| 反应物多、产物少（$Q < 1$） | $< 0$ | 更大：电池推得更有力 |
| 产物多、反应物少（$Q > 1$） | $> 0$ | 更小：电池变弱 |

电池工作时产物不断积累，$Q$ 增大，所以电压慢慢下降。 {.star}

$\frac{RT}{F}$ 的单位最后是伏特：

$$\frac{RT}{F} = \frac{\frac{J}{\cancel{mol}\cdot\cancel{K}}\cdot\cancel{K}}{\frac{\text{库仑}}{\cancel{mol}}} = \boxed{\frac{J}{\text{库仑}} = V}$$

## 平衡时 {#at-equilibrium}

电池达到平衡时，它就是一个没电的电池：$E_{cell} = 0$，且 $Q = K$。

$$0 = E^{\circ}_{cell} - \frac{0.0592\ V\cdot\log(K)}{n}$$

!!! formula "平衡时的 E°cell 与 K"
    $$E^{\circ}_{cell} = \frac{0.0592\ V\cdot\log(K)}{n}$$

    在 $298\ K$ 时。变形：$\log(K) = \dfrac{n\cdot E^{\circ}_{cell}}{0.0592\ V}$。

!!! example "例题：Zn/Cu 电池的 K"
    $E^{\circ}_{cell} = +1.10\ V$，$n = 2$。

    $$
    \begin{aligned}
    \log(K) &= \frac{n\cdot E^{\circ}_{cell}}{0.0592\ V} = \frac{2\cdot(1.10\ \cancel{V})}{0.0592\ \cancel{V}} = 37.162 \\
    K &= 10^{37.162} = \boxed{1.45\cdot10^{37}}
    \end{aligned}
    $$

    ∴ $K \gg 1$：产物占绝对优势，与 $E^{\circ}_{cell} > 0$ 和 $\Delta G^{\circ} < 0$ 一致。
