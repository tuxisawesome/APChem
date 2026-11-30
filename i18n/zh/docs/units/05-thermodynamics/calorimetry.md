---
title: 量热法
unit: 5
description: 如何测量热 (q)——咖啡杯量热计与弹式量热计、热容 C 与比热容 c、计算反应热的公式，以及热流量热法（求金属的比热容）。
sources:
  - {nb: "1", pages: "81-87, 89"}
dates: ["11/10/26", "11/11/26"]
tags: [calorimetry, calorimeter, heat capacity, specific heat, q, dissolution, combustion, heat flow]
source_hash: 55f82e2a8bc6
---

## 如何测量热 (q) {#how-to-measure-heat-q}

热 ($q$) 通过**量热法 (calorimetry)** 来测量，所用的仪器是**量热计 (calorimeter)**。

**量热法 (calorimetry)**
:   计算或测量反应热 ($q_{rxn}$) 的过程。

**量热计 (calorimeter)**
:   用来测量反应热的仪器。

## 两种量热计 {#two-types-of-calorimeter}

量热计有两种，一种轻，一种重：

<div class="cols" markdown>
<div markdown>
**咖啡杯量热计 (coffee cup calorimeter)** 由**泡沫塑料 (styrofoam)** 制成，**很轻**。

```apparatus
parts:
  - {type: coffee-cup, id: cc, fill: 0.55}
labels:
  - {text: 泡沫塑料, to: cc.cup, side: right}
caption: 咖啡杯量热计
```

</div>
<div markdown>
**弹式量热计 (bomb calorimeter)** 由**金属**制成，**很重**。里面可能装水，也可能不装水。

```apparatus
parts:
  - {type: bomb-calorimeter, id: b}
labels:
  - {text: 金属, to: b.bomb, side: left}
  - {text: 水, to: b.water, side: right}
caption: 弹式量热计
```

</div>
</div>

## 热容 (C) 与比热容 (c) {#heat-capacity-c-vs-specific-heat-c}

大写 $C$ 和小写 $c$ 含义不同，所以大小写很重要：

!!! formula "C（大写）与 c（小写）"
    | 符号 | 名称 | 描述的对象 | 单位 |
    |---|---|---|---|
    | $C$（大写） | **热容 (heat capacity)** | 量热计 | $\dfrac{J}{{}^{\circ}C}$ |
    | $c$（小写） | **比热容 (specific heat)** | 物质 | $\dfrac{J}{g\cdot {}^{\circ}C}$ |

**热容 (heat capacity)** ($C$)
:   使温度升高 **1 °C** 所需的热量 ($q$)。
    单位：$\dfrac{J}{{}^{\circ}C}$。

**摩尔热容 (molar heat capacity)**（某物质的）
:   以**一摩尔**物质为基准的热容。

## 计算反应热的公式 {#equations-used-to-measure-the-heat-of-a-reaction}

这些公式把热 ($q$) 和温度变化 ($\Delta t$) 联系起来。

### 基本公式 {#basic-equations}

所有的 $q$ 值加起来等于零：

!!! formula "量热法能量守恒"
    $$
    \begin{aligned}
    q_{system} + q_{surroundings} &= 0\\
    q_{reaction} + q_{calorimeter} &= 0
    \end{aligned}
    $$

### 计算 q 的公式 {#formulas-to-calculate-q}

热与温度变化成正比，即 $q \propto \Delta t$。用热容（大写 $C$）表示：

!!! formula "由热容求热 (q = CΔt)"
    $$q_{calorimeter} = C\Delta t \qquad \text{（大写 } C\text{）}$$

热也与质量成正比，即 $q \propto m\cdot\Delta t$。用比热容（小写 $c$）表示：

!!! formula "由比热容求热 (q = mcΔt)"
    $$q_{solution} = mc\cdot\Delta t \qquad \text{（小写 } c\text{）}$$

两个公式中，$\Delta t$ 都是温度变化，永远是末温减初温：

!!! formula "温度变化 (Δt)"
    $$\Delta t = t_{final} - t_{initial}$$

### 计算反应热的总公式 {#overall-equation-to-calculate-the-heat-of-reaction}

把两者合在一起，就得到反应热 ($q_{rxn}$)：

!!! formula "反应热（量热计 + 溶液）"
    $$
    \begin{aligned}
    q_{rxn} + C\Delta t + mc\Delta t &= 0\\
    q_{rxn} + q_{calorimeter} + q_{solution} &= 0\\
    q_{rxn} &= -(C\Delta t + mc\Delta t)
    \end{aligned}
    $$

## 溶解反应 {#dissolution-reaction}

在**溶解反应 (dissolution reaction)** 中，离子化合物（盐）溶解在水中：
离子化合物（盐）+ $\ce{H2O}$。在 $mc\Delta t$ 一项中，盐和水都要算进去：

!!! formula "溶解：mcΔt 中的 m 和 c"
    $$
    \begin{aligned}
    m &= \text{mass}_{salt} + \text{mass}_{water}\\
    c &= \text{水的比热容}
    \end{aligned}
    $$

## 燃烧反应 {#combustion-reaction}

在**燃烧反应 (combustion reaction)** 中，烃在氧气中燃烧，此时的反应热就是燃烧热：

!!! formula "燃烧反应热"
    $$
    \begin{gathered}
    q_{reaction} = q_{combustion}\\
    \ce{C_{x}H_{y} + O2 -> CO2 + H2O}
    \end{gathered}
    $$

## 热流量热法 {#heat-flow-calorimetry}

!!! objective "学生能够"
    - 在给定的 FRQ 中，用量热法公式求出未知量。
    - 解释热流量热法（定义和一道例题）。
    - 定义焓 ($H$) 以及计算 $\Delta H^{\circ}_{rxn}$ 的方法（见 [焓](enthalpy.md)）。

在**热流量热法 (heat flow calorimetry)** 中，把一个热的物体放进较冷的水里。热从热物体流向水，
直到**温度达到一致**：两者最终的温度相同。

<div class="cols" markdown>
<div markdown>

```apparatus
parts:
  - {type: rod, id: rod, hot: true}
  - {type: beaker, id: bucket, style: cup, fill: 0.55, liquid: blue}
labels:
  - {text: "热金属棒\nt_{initial} = 95 °C", to: rod.bottom, side: bottom}
  - {text: "一桶水\nt_{initial} = 25 °C", to: bucket.bottom, side: bottom}
caption: 之前
```

</div>
<div markdown>

```apparatus
parts:
  - {type: beaker, id: bucket, style: cup, fill: 0.62, liquid: blue, at: [0, 0]}
  - {type: rod, id: rod, height: 150, at: [6, -8]}
labels:
  - {text: "水桶中的金属棒\nt = 45 °C", to: bucket.bottom, side: bottom}
  - {text: "温度\n达到一致", to: bucket.liquid, side: right, arrow: true}
caption: 之后
```

</div>
</div>

没有热量损失：金属放出的热就是水吸收的热，所以两个 $q$ 值加起来等于零。

!!! formula "热流：金属 + 水"
    $$
    \begin{aligned}
    q_{metal} &= m_{metal}\cdot c_{metal}\cdot\Delta t_{metal}\\
    q_{water} &= m_{water}\cdot c_{water}\cdot\Delta t_{water}\\
    q_{metal} + q_{water} &= 0
    \end{aligned}
    $$

<div class="admonition example" markdown>
<p class="admonition-title">例题：金属的比热容</p>

一个量热计中装有 **125 g 水**，初温为 **21 °C**。把一块 **35.0 g 的金属样品**加热到 **99.8 °C**，
然后放入量热计中。水和金属的末温为 **23.1 °C**。计算**该金属的比热容**。

一定要写出解读 (decode) 栏！ {.star}

<div class="cols sidebar" markdown>
<div markdown>

从热流公式出发，写出每一个 $q$：

$$q_{metal} + q_{\ce{H2O}} = 0$$

$$[m_{metal}\cdot c_{metal}\cdot\Delta t_{metal}] + [m_{\ce{H2O}}\cdot c_{\ce{H2O}}\cdot\Delta t_{\ce{H2O}}] = 0$$

代入解读栏中的数值：

$$[35.0\ \text{g}\cdot c_{metal}\cdot -76.7\ {}^{\circ}C] + [125\ \text{g}\cdot 4.184\ \tfrac{J}{g\cdot{}^{\circ}C}\cdot 2.1\ {}^{\circ}C] = 0$$

解出 $c_{metal}$：

$$c_{metal} = \frac{125\ \text{g}\cdot 4.184\ \tfrac{J}{g\cdot{}^{\circ}C}\cdot 2.1\ {}^{\circ}C}{35.0\ \text{g}\cdot 76.7\ {}^{\circ}C} = \frac{1098\ \text{J}}{2685\ \text{g}\cdot{}^{\circ}C}$$

$$\therefore\ \boxed{c_{metal} = 0.409\ \tfrac{J}{g\cdot{}^{\circ}C}}$$

</div>
<div markdown>

**解读 FRQ (Decode FRQ)**

$\ce{H2O}$
:   $m_{\ce{H2O}} = 125\ \text{g}$
:   $t_{initial} = 21.0\ {}^{\circ}C$
:   $c_{\ce{H2O}} = 4.184\ \tfrac{J}{g\cdot{}^{\circ}C}$

金属
:   $m_{metal} = 35.0\ \text{g}$
:   $t_{initial} = 99.8\ {}^{\circ}C$
:   $c_{metal} = \,?$

$\ce{H2O}$ 和金属
:   $t_{final} = 23.1\ {}^{\circ}C$
:   $\Delta t_{\ce{H2O}} = 23.1 - 21.0 = 2.1\ {}^{\circ}C$
:   $\Delta t_{metal} = 23.1 - 99.8 = -76.7\ {}^{\circ}C$

</div>
</div>

金属**变冷**（$\Delta t$ 为负，所以 $q_{metal} < 0$），水**变热**（$q_{\ce{H2O}} > 0$）。水的比热容来自
[水的基本数据](thermochemistry-basics.md#water-facts-specific-heat)；如何折纸来写解读栏，见
[学习技巧](../../study-skills.md#how-to-process-an-frq)。

</div>

!!! note "文化小知识"
    ![一个传统的铜制热水器 (bamb)：锤打而成的铜罐，中间穿过一根烟囱管，带一个黄铜水龙头，下面是炉栅](../../assets/img/copper-water-heater.jpg){ .note-photo loading=lazy }

    在印度，女孩通过包办婚姻出嫁时，父母会给她钱和家具等生活必需品。常见的一件陪嫁是
    **铜制热水器**：在里面烧煤和煤油来把水加热。

    <small>图片：铜制热水器 (*bamb*)，作者 [Rohini Bhagat](https://commons.wikimedia.org/wiki/File:%E0%A4%AC%E0%A4%82%E0%A4%AC.jpg)，
    [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)，来自 Wikimedia Commons（已调整尺寸）。</small>
