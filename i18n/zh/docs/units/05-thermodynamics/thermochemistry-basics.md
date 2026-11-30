---
title: 热化学
unit: 5
description: 反应中的热——通过温度变化 (Δt) 测量热、能量单位、水的基本数据与比热容、体系与环境，以及吸热与放热。
sources:
  - {nb: "1", pages: "79-80"}
dates: ["11/10/26"]
tags: [thermochemistry, heat, specific heat, endothermic, exothermic, system, surroundings]
source_hash: c2369f736db3
---

## 反应中的热 {#heat-in-reactions}

**热化学 (thermochemistry)** 研究的是反应中的热。热可以通过**温度变化 (temperature change)** 来测量
（$\Delta t$，温度用小写的 $t$ 表示）：

!!! formula "温度变化 Δt"
    $$\Delta t = t_{final} - t_{initial}$$

## 单位 {#units}

热是能量的一种形式，所以用**焦耳 (joule, J)** 来度量：

!!! formula "能量单位"
    国际单位制 (SI) 单位：$\dfrac{kg\cdot m^2}{s^2} = \text{焦耳 (J)}$

    $1000\ J = 1\ kJ$

    $1\ \text{卡 (cal)} = 4.184\ J$

## 水的基本数据与比热容 {#water-facts-specific-heat}

比热容（小写 $c$）是按每克、每度来计算的：

**比热容 (specific heat)** ($c$)
:   使 **1 g** 物质的温度升高 **1 °C** 所需的热量。
    单位：$\dfrac{J}{g\cdot {}^{\circ}C}$。

下面是需要记住的关于水的数据：

!!! formula "水的基本数据"
    - 沸点：$100\ {}^{\circ}C$
    - 凝固点：$0\ {}^{\circ}C$
    - 密度：$1\ \dfrac{g}{mL}$

!!! formula "水的比热容"
    $$c_{water} = 4.184\ \frac{J}{g\cdot {}^{\circ}C}$$

## 体系与环境 {#system-vs-surroundings}

有两个词汇用来描述热在哪里：

**体系 (system)**
:   研究所针对的那一部分（即反应本身）。

**环境 (surroundings)**
:   与体系直接接触的一切。

```apparatus
parts:
  - {type: beaker, id: cup, style: cup, fill: 0.5, liquid: blue}
labels:
  - {text: 环境, to: cup.wall}
  - {text: "体系\n（反应）", to: cup.liquid, arrow: true}
caption: 体系与环境
```

## 吸热与放热 {#endothermic-vs-exothermic}

热的流动方向决定了一个反应是吸热 (endothermic) 还是放热 (exothermic)：

| | **吸热** | **放热** |
|---|---|---|
| 热的流向 | 从环境流向体系 | 从体系流向环境 |
| 体系在 | **吸收**热 ($q$) | **放出**热 ($q$) |
| 热写作 | 反应物 | 生成物 |

<div class="cols" markdown>
<div markdown>
!!! formula "吸热 (q > 0, ΔH > 0)"
    $$
    \begin{gathered}
    \ce{A + B} + \text{热} \ce{-> C + D}\\
    q > 0,\quad \Delta H > 0
    \end{gathered}
    $$
</div>
<div markdown>
!!! formula "放热 (q < 0, ΔH < 0)"
    $$
    \begin{gathered}
    \ce{A + B -> C + D} + \text{热}\\
    q < 0,\quad \Delta H < 0
    \end{gathered}
    $$
</div>
</div>
