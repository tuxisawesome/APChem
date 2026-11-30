---
title: 热力学第一定律
unit: 5
description: 能量守恒——ΔE = q + w、热和功的正负号、气体膨胀或压缩时所做的功 (w = −PΔV)、恒压与恒容下的 ΔE，以及有气体参与的反应中的 ΔE = ΔH − RTΔng。
sources:
  - {nb: "class-notes", pages: "97, 102-104, 106, 113"}
dates: ["11/16/26", "11/17/26"]
tags: [first law, internal energy, ΔE, work, PΔV, heat, constant pressure, constant volume, Δng]
source_hash: 986f005a0a39
---

!!! objective "学生能够"
    - 定义热力学第一定律、[第二定律](spontaneity-entropy.md#second-law-of-thermodynamics)和
      [第三定律](spontaneity-entropy.md#third-law-of-thermodynamics)。

## 能量守恒 {#energy-is-conserved}

热力学第一定律就是把能量守恒定律应用到反应及其环境上。

**热力学第一定律 (first law of thermodynamics)**
:   宇宙的能量是恒定的：能量既不能被创造，也不能被消灭，只能从一种形式转化为另一种形式。

第一定律有三种表述方式：

1. “宇宙的能量是恒定的。”能量既不能被创造，也不能被消灭；只能从一种形式转化为另一种形式。
2. “体系能量的变化与其环境能量的变化大小相等、符号相反。”
3. “在某一过程中，体系能量的变化等于体系与环境之间交换的热 ($q$) 与功 ($w$) 之和”：$\Delta E = w + q$。

表述 2 写成方程式：

!!! formula "第一定律：宇宙的能量"
    $$\Delta E_{system} + \Delta E_{SURR} = 0 = \Delta E_{universe}$$

这里的体系就是反应 (RXN)（[体系与环境](thermochemistry-basics.md#system-vs-surroundings)）。

## 内能：ΔE = q + w {#internal-energy-e-q-w}

体系的能量 (内能, internal energy) 通过两种方式变化：热 ($q$) 和功 ($w$)。

!!! formula "第一定律 (ΔE = q + w)"
    $$\Delta E_{RXN} = q + w$$

    $q$ = 体系交换的热，$w$ = 对体系做的功 ($+$) 或体系对外做的功 ($-$)。

**热 (heat)** ($q$)
:   由于温度差而流入或流出体系的能量：热流入体系时为 $+$，热流出体系时为 $-$。

**功 (work)** ($w$)
:   力使物体移动时所传递的能量，例如气体推动活塞：在过程中对体系做功时为 $+$，体系对外做功时为 $-$。

| | 热的流向 | 过程 | 不做功时 |
|:-:|---|---|---|
| $q > 0$ | **流入**体系（来自环境） | [吸热](thermochemistry-basics.md#endothermic-vs-exothermic) | $\Delta E > 0$：体系的能量增加 |
| $q < 0$ | **流出**体系（流向环境） | 放热 | $\Delta E < 0$：体系的能量减少 |

| | **膨胀** | **压缩** |
|---|---|---|
| 体积 | $\Delta V > 0$ | $\Delta V < 0$ |
| 功 | $w_{expansion} = (-)$ | $w_{contraction} = (+)$ |
| 能量流向 | Sys → SURR | SURR → Sys |

## 气体所做的功 (w = −PΔV) {#work-done-by-a-gas-w-pv}

考虑一个简单的过程：水在 373 K 时蒸发：

$$\ce{H2O(l) -> H2O(g)}$$

水蒸气克服大气压 ($P_{atm}$)，把面积为 $A$ 的活塞向上推动了一段距离 $\Delta l$：

```apparatus
parts:
  - {type: piston, id: p, start: 0.3, end: 0.62}
labels:
  - {text: 环境 (SURR), to: p.rod, side: right}
  - {text: "面积 A", to: p.piston, side: right}
  - {text: "末位置", to: p.piston, side: left}
  - {text: "初位置", to: p.initial, side: left}
  - {text: 体系, to: p.gas, side: right}
caption: 气体推动活塞膨胀
```

功等于力乘以位移。施加的力等于压强乘以面积，而面积乘以位移就是体积的变化：

$$
\begin{aligned}
F_{app} &= P_{atm}\cdot A \\
w &= F_{app}\cdot \Delta l \\
w &= (P_{atm}\cdot A)\cdot \Delta l = P_{atm}\cdot\Delta V
\end{aligned}
$$

由于是体系对环境做功，所以 $w$ 为负：

!!! formula "膨胀功"
    $$w = -P_{atm}\Delta V$$

    $P_{atm}$ = 气体所对抗的外界（大气）压强。

代入第一定律：

!!! formula "含膨胀功的第一定律"
    $$\Delta E = q - P\Delta V$$

## 恒压与恒容 {#constant-pressure-vs-constant-volume}

**在恒压下**，热就是焓变：$q_p = \Delta H_{RXN}$（[焓](enthalpy.md#enthalpy-h)）。因此：

!!! formula "恒压下的 ΔE"
    $$\Delta E_{RXN} = \Delta H_{RXN} - P\Delta V$$

**在恒容下**，没有任何东西移动：$\Delta V = 0$，所以 $P\Delta V = 0$，$w = 0$。全部能量变化都是热：
$\Delta E = w + q = -P_{atm}\Delta V + q = q_v$。

!!! formula "ΔE = qv 与 ΔH = qp"
    $$\Delta E_{RXN} = q_v \qquad ; \qquad \Delta H_{RXN} = q_p$$

比较恒容下的热与恒压下的热：

!!! formula "qv 与 qp"
    $$q_v = q_p - P\Delta V \qquad\text{或}\qquad \Delta E_{RXN} = \Delta H_{RXN} - P\Delta V$$

| | **恒压** | **恒容** |
|---|---|---|
| 功 | $w = -P\Delta V$ | $w = 0$ |
| 测得的热是 | $q_p = \Delta H_{RXN}$ | $q_v = \Delta E_{RXN}$ |
| [量热计](calorimetry.md#two-types-of-calorimeter) | 咖啡杯式（与空气相通） | 弹式（密封） |

## 有气体参与的反应 (ΔE = ΔH − RTΔng) {#reactions-with-gases-e-h-rtng}

气体所占的空间远大于液体或固体，所以只需要考虑气体的体积。

以 1 mol 水的蒸发 $\ce{1H2O(l) -> 1H2O(g)}$ 为例：

- $V_{(g)} \ggg V_{(l)}$，所以 $\Delta V = V_{(g)} - V_{(l)} \approx V_{(g)}$。
- 由[理想气体定律 (ideal gas law)](../01-foundations-1/ideal-gas-equations.md)，1 mol 气体的 $V_{(g)} = \dfrac{RT}{P}$。
- 所以 $w = -P_{atm}\cdot\dfrac{RT}{P} = -RT$，且 $\Delta E_{RXN} = \Delta H_{RXN} - RT$。

!!! formula "生成 1 mol 气体时的功"
    $$w = -RT \qquad (\text{对 1 mol})$$

!!! formula "生成 1 mol 气体时的 ΔE"
    $$\Delta E_{RXN} = \Delta H_{RXN} - RT \qquad (\text{对 1 mol})$$

对于一个反应，要用**气体物质的量的变化**，$\Delta n_g$：

!!! formula "气体物质的量的变化 (Δng)"
    $$\Delta n_g = \Sigma n_g\ \text{生成物} - \Sigma n_g\ \text{反应物}$$

    只数气体，并使用系数。

!!! formula "由 Δng 求功"
    $$w = -P_{ext}\Delta V = -RT\Delta n_g$$

因此，把功代入第一定律：

!!! formula "有气体参与的反应的 ΔE"
    $$\Delta E_{RXN} = \Delta H_{RXN} - RT\Delta n_g \qquad\text{或}\qquad q_v = q_p - RT\Delta n_g$$

!!! formula "气体常数 R（能量单位）"
    $$R = 8.314\ \frac{J}{mol\,K}$$

    涉及能量 (J) 时用这个 $R$ 值。$0.0821\ \frac{L\cdot atm}{mol\cdot K}$ 则用于以 L 和 atm 为单位的气体定律题目。

例如，在合成氨的反应中：

$$\ce{N2(g) + 3H2(g) -> 2NH3(g)}$$

- 反应物的 $\Sigma n_g$ $= 3 + 1 = 4$
- 生成物的 $\Sigma n_g$ $= 2$
- $\Delta n_g = 2 - 4 = -2$

$$w = -P_{ext}\Delta V = -P_{ext}(V_{products} - V_{reactants})$$

$V_{products} = 2RT/P$，$V_{reactants} = 4RT/P$，因为反应物中有 4 mol 气体
（1 mol $\ce{N2}$ + 3 mol $\ce{H2}$）：

$$\Rightarrow\ w = -(2 - 4)RT = +2RT$$

气体被压缩（4 mol 气体变成 2 mol），所以是环境对体系做功，$w$ 为正。
