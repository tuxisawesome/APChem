---
title: 电镀
unit: 6
description: 用电解池电镀，以及析出多少金属——电流 × 时间 = 电荷量、法拉第常数，以及从秒到克的化学计量换算链。
sources:
  - {nb: "1", pages: "116-117"}
dates: ["12/14/26"]
tags: [electrochemistry, electroplating, electrolytic cell, Faraday's constant, stoichiometry]
source_hash: 9c991495ed7a
---

## 什么是电镀 {#what-electroplating-is}

[电解池](electrolysis.md)最常见的用途是**电镀 (electroplating)**：用电源在物体表面镀上一层薄薄的金属
（铜、银、铬、金……）。

**电镀 (electroplating)**
:   用电解池把溶液中的金属离子还原到作为阴极的物体上，在它表面镀上一层这种金属。

镀铜的装置：

- 要镀的物体作**阴极 (cathode)**：$\ce{Cu^2+(aq) + 2e- -> Cu(s)}$ 在它上面积累。
- 一根镀层金属的棒作**阳极 (anode)**：$\ce{Cu(s) -> Cu^2+(aq) + 2e-}$ 溶解，补充被消耗的离子，所以溶液的
  浓度保持不变（见[用铜电极电解 CuSO₄](electrolysis.md#electrolysis-of-cuso4)）。

```apparatus
parts:
  - type: electrolytic-cell
    left: "Cu 棒（阳极）"
    right: "物体（阴极）"
    liquid: blue
    particles: [{text: "Cu^{2+}", n: 4}, {text: "SO4^{2-}", n: 4, color: 2}]
labels:
  - {text: "Cu → Cu^{2+} + 2e^{-}", to: electrolytic-cell.left_electrode, side: left}
  - {text: "Cu^{2+} + 2e^{-} → Cu(s)", to: electrolytic-cell.right_electrode, side: right}
caption: "镀铜：Cu 棒溶解，铜在物体上积累"
```

## 析出多少金属？ {#how-much-metal-is-deposited}

析出金属的量只取决于通过电池的**电子有多少**，而这由电流和时间决定。

**安培 (ampere)** (A)
:   电流的单位：每秒有一库仑电荷通过某一点（$1\ A = 1\ \frac{C}{s}$）。

**库仑 (coulomb)** (C)
:   电荷的单位；一摩尔电子带 $96485\ C$ 的电荷。

!!! formula memorize "传输的电荷量"
    $$q = I\cdot t \qquad\qquad \text{安培}\cdot\text{秒} = \text{库仑 (C)}$$

    $I$ = 电流 (A)，$t$ = 时间（**秒**），$q$ = 传输的电荷量 (C)。

!!! formula "法拉第常数（作为换算因子）"
    $$F = \frac{96485\ C}{1\ mol\ e^-}$$

    把 1 mol 电子从阳极转移到阴极需要 $96485\ C$。

有了电荷量，剩下的就是普通的[化学计量](../01-foundations-1/stoichiometry.md)，配平的半反应给出电子与金属的
物质的量之比：

$$\text{分} \rightarrow \text{秒} \xrightarrow{\ \times\,A\ } C \xrightarrow{\ \div\,96485\ } mol\ e^- \xrightarrow{\text{半反应}} mol\ \text{金属} \xrightarrow{\ \times\,\text{摩尔质量}\ } g$$

- 标注单位至关重要：每个单位都写出来并约掉。 {.star}
- 除非题目另有说明，"多少"总是指**克**。
- 时间必须用**秒**，因为安培是每*秒*的库仑数。

## 例题：镀铜 {#example-plating-copper}

!!! example "例题：10 安培电流通过 Cu²⁺ 溶液 20 分钟"
    如果 10 安培的电流通过含 $\ce{Cu^2+}$ 溶液的电池 20 分钟，会析出多少铜金属？

    **1. 把时间换成秒**

    $$\frac{20\ \cancel{min}}{1}\cdot\frac{60\ s}{1\ \cancel{min}} = 1200\ s$$

    **2. 传输的电荷量**

    $$q = I\cdot t = (10\ A)\cdot(1200\ s) = 12000\ C$$

    **3. 配平半电池反应**

    $$\ce{Cu^2+ + 2e- -> Cu(s)} \qquad 2\ mol\ e^- \text{ 对应 } 1\ mol\ Cu$$

    **4. 化学计量：C → mol e⁻ → mol Cu → g Cu**

    $$12000\ \cancel{C}\cdot\frac{1\ \cancel{mol\ e^-}}{96485\ \cancel{C}}\cdot\frac{1\ \cancel{mol\ Cu}}{2\ \cancel{mol\ e^-}}\cdot\frac{63.55\ g\ Cu}{1\ \cancel{mol\ Cu}} = \boxed{3.95\ g\ Cu}$$

    （12000 C 就是 $0.124\ mol\ e^-$，生成 $0.0622\ mol$ Cu。）

同一条换算链也可以倒过来用：要求镀出一定质量所需的**时间**，就按 g → mol 金属 → mol e⁻ → C 计算，再除以电流。 {.star}
