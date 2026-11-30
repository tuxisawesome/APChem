---
title: 酸碱滴定
unit: 4
description: 滴定的基本术语，四种滴定曲线（SA + SB、WA + SB、WB + SA、WB + WA）及其等当点的 pH，由半等当点求 pKa，以及如何选择指示剂。
sources:
  - {nb: "1", pages: "18"}
  - {nb: "class-notes", pages: "52, 56-58, 93-96"}
tags: [titration, titration curves, equivalence point, half-equivalence point, indicators, pKa, buffers]
source_hash: 558617d1dfa4
---

!!! objective "学生能够"
    由滴定曲线确定弱酸的 $\text{p}K_a$。

## 什么是滴定 {#what-a-titration-is}

**滴定 (titration)** 是测定**未知溶液浓度**的一种方法。把已知浓度的溶液（**滴定剂 (titrant)**）从滴定管中加入一定体积的未知溶液（**被滴定物 (analyte)**）中，直到反应完全。知道加入了多少体积的滴定剂，就能算出被滴定物的浓度。

在**酸碱滴定 (acid–base titration)** 中，滴定剂和被滴定物分别是酸和碱，随着滴定剂的加入，通过 **pH 的变化**来跟踪滴定过程。实验装置（滴定管、锥形瓶、指示剂）和物质的量之比的计算见[净离子方程式与滴定](../02-foundations-2/net-ionic-equations-titration.md#titration)。

### 滴定术语 {#titration-vocabulary}

描述任何滴定和滴定曲线都要用到这些术语。

**滴定剂 (Titrant)**
:   **浓度已知**（加入的体积也已知）的溶液，装在滴定管中。把它加入另一种需要测定浓度的溶液中。

**被滴定物 (Titrand / analyte)**
:   **需要测定浓度**的溶液（体积已知，浓度未知），装在锥形瓶中。

**等当点 (Equivalence point, EQ point)**
:   加入的滴定剂**恰好足以完全中和**被滴定物的那一点。酸的物质的量与碱的物质的量（按物质的量之比）相当，所以溶液中只含**盐和水**。

**指示剂 (Indicator)**
:   加入被滴定物中的一种**弱酸或弱碱**，在等当点附近**变色**，使人能看出等当点。

**终点 (End point)**
:   **指示剂变色**的那一点。选对指示剂，终点就会落在等当点上。

**滴定曲线 (Titration curve)**
:   以**被滴定溶液的 pH**（y 轴）对**加入的滴定剂体积**（x 轴）作的图。

**半等当点 (Half-equivalence point, ½ EQ point)**
:   已加入到达等当点所需体积的**一半**的那一点。一半的弱酸已转化为它的共轭碱，所以 $[\text{WA}] = [\text{C.B}]$，且 $\text{pH} = \text{p}K_a$。

**缓冲区 (Buffer region / buffering region)**
:   弱酸（或弱碱）滴定曲线在等当点**之前**的平坦部分。锥形瓶中同时有弱酸**和**它的共轭碱，构成[缓冲溶液](buffers.md)，所以 pH 只变化一点点。

!!! formula "等当点处"
    $$\text{酸的 mol} = \text{碱的 mol} \quad (\text{按物质的量之比})$$
    $$\underbrace{\ce{HCl}}_{\text{酸}} + \underbrace{\ce{NaOH}}_{\text{碱}} \ce{->[at EQ point]} \underbrace{\ce{NaCl}}_{\text{盐}} + \ce{H2O}$$

终点是你**看到**的；等当点是**化学上**的。 {.star}

!!! example "例题：求被滴定物的浓度"
    **题目：** 用 0.100 M NaOH 滴定 25.0 mL 浓度未知的 HCl。加入 20.0 mL NaOH 时到达等当点。$[\ce{HCl}]$ 是多少？

    **1. 方程式（及标注）。** 物质的量之比 1 : 1。

    $$\underset{\text{被滴定物}}{\overset{\text{SA}}{\ce{1HCl}}} + \underset{\text{滴定剂}}{\overset{\text{SB}}{\ce{1NaOH}}} \ce{->[stoic step]} \ce{NaCl + HOH}$$

    | | $\ce{HCl}$ | $\ce{NaOH}$ |
    |---|:-:|:-:|
    | **L** | 0.0250 L | 0.0200 L |
    | **M** | ? | 0.100 M |
    | **mol** | ? | $0.0200\ \cancel{\text{L}}\cdot 0.100\ \dfrac{\text{mol}}{\cancel{\text{L}}} = 0.00200\ \text{mol}$ |

    **2. 物质的量之比**（1 HCl : 1 NaOH）：

    $$0.00200\ \text{mol NaOH}\cdot\frac{1\ \text{mol HCl}}{1\ \text{mol NaOH}} = 0.00200\ \text{mol HCl}$$

    **3. 被滴定物的物质的量浓度：**

    $$[\ce{HCl}] = \frac{0.00200\ \text{mol}}{0.0250\ \text{L}} = \boxed{0.0800\,\text{M}}$$

## 滴定曲线 {#titration-curves}

**滴定曲线 (titration curve)** 以被滴定物的 pH（y 轴）对加入的滴定剂体积（x 轴）作图。曲线的形状以及等当点处的 pH，取决于酸和碱是强还是弱。等当点位于**陡峭（竖直）突跃的中点**。

### 1. 强酸 + 强碱 {#1-strong-acid-strong-base}

HCl 是**被滴定物**（在锥形瓶中），NaOH 是**滴定剂**（在滴定管中）。

<div class="cols" markdown>
<div markdown>

```graph
x: {min: 0, max: 90, ticks: [25, 50, 75]}
y: {label: pH, min: 0, max: 14, ticks: [2, 4, 6, 8, 10, 12]}
curves:
  - points: [[0, 1.0], [25, 1.48], [40, 1.95], [45, 2.28], [47.5, 2.59], [49, 3.0], [49.5, 3.3], [49.8, 3.7], [49.9, 4.0], [50, 7.0], [50.1, 10.0], [50.2, 10.3], [50.5, 10.7], [51, 11.0], [53, 11.43], [55, 11.68], [65, 12.12], [75, 12.3], [90, 12.46]]
annotations:
  - segment: {from: [0, 7], to: [50, 7]}
  - segment: {from: [50, 0], to: [50, 7]}
  - point: [50, 7]
    text: "等当点 (pH = 7)"
  - text: "加入的滴定剂体积 (mL)"
    at: [45, -3.1]
caption: 用 NaOH（SB，滴定剂）滴定 HCl（SA，被滴定物）
```

</div>
<div markdown>

$$\overset{\text{SA}}{\ce{HCl}} + \overset{\text{SB}}{\ce{NaOH}} \ce{->[stoic step]} \ce{NaCl + HOH}$$

- pH 起点很低，并一直保持较低（剩余大量 $\ce{H+}$）。
- 接近等当点时 pH 直线上升——一个**很高的竖直突跃**。
- **等当点 pH = 7**（中性）：只剩下 $\ce{NaCl}$ 和水。
- 没有缓冲区：强酸没有可以起缓冲作用的共轭碱。

</div>
</div>

### 2. 弱酸 + 强碱 {#2-weak-acid-strong-base}

$\ce{CH3COOH}$ 是**被滴定物**，NaOH 是**滴定剂**。

<div class="cols" markdown>
<div markdown>

```graph
x: {min: 0, max: 90, ticks: [25, 50, 75]}
y: {label: pH, min: 0, max: 14, ticks: [2, 4, 6, 8, 10, 12]}
curves:
  - points: [[0, 2.87], [2, 3.37], [5, 3.79], [10, 4.14], [17, 4.45], [25, 4.74], [33, 5.03], [40, 5.34], [45, 5.7], [47, 5.94], [48, 6.12], [49, 6.43], [49.5, 6.74], [49.8, 7.13], [50, 8.72], [50.2, 10.3], [50.5, 10.7], [51, 11.0], [53, 11.43], [55, 11.68], [65, 12.12], [75, 12.3], [90, 12.46]]
annotations:
  - segment: {from: [0, 8.72], to: [50, 8.72]}
  - segment: {from: [50, 0], to: [50, 8.72]}
  - point: [50, 8.72]
    text: "等当点 (pH > 7)"
  - point: [25, 4.74]
  - text: "半等当点"
    at: [27, 3.4]
    anchor: start
  - arrow: {from: [5, 6.6], to: [45, 6.6], heads: both}
  - text: "缓冲区"
    at: [25, 7.1]
  - text: "加入的滴定剂体积 (mL)"
    at: [45, -3.1]
caption: 用 NaOH（SB，滴定剂）滴定 CH3COOH（WA，被滴定物）
```

</div>
<div markdown>

$$\overset{\text{WA}}{\ce{CH3COOH}} + \overset{\text{SB}}{\ce{OH-}} \ce{->[stoic step]} \underset{\text{共轭碱}}{\ce{CH3COO-}} + \ce{HOH}$$

- pH 起点比强酸高（弱酸只部分电离）。
- 等当点之前**发生缓冲作用**，所以那一段曲线是平的。
- **半等当点：** $\text{pH} = \text{p}K_a$，即 $\ce{CH3COOH}$ 的 pKa（$4.74$）。
- 竖直突跃比 SA + SB 的短。
- **等当点 pH > 7**（碱性，约 9）：剩下的是共轭碱 $\ce{CH3COO-}$。

</div>
</div>

### 3. 弱碱 + 强酸 {#3-weak-base-strong-acid}

$\ce{NH3}$ 是**被滴定物**，HCl 是**滴定剂**。这是往碱里加酸，所以这条曲线是**向下走**的。

<div class="cols" markdown>
<div markdown>

```graph
x: {min: 0, max: 90, ticks: [25, 50, 75]}
y: {label: pH, min: 0, max: 14, ticks: [2, 4, 6, 8, 10, 12]}
curves:
  - points: [[0, 11.13], [2, 10.63], [5, 10.21], [10, 9.86], [17, 9.55], [25, 9.26], [33, 8.97], [40, 8.66], [45, 8.3], [47, 8.06], [48, 7.88], [49, 7.57], [49.5, 7.26], [49.8, 6.87], [50, 5.3], [50.2, 3.7], [50.5, 3.3], [51, 3.0], [53, 2.54], [55, 2.32], [65, 1.88], [75, 1.7], [90, 1.54]]
annotations:
  - segment: {from: [0, 5.3], to: [50, 5.3]}
  - segment: {from: [50, 0], to: [50, 5.3]}
  - point: [50, 5.3]
    text: "等当点 (pH < 7)"
  - point: [25, 9.26]
    text: "半等当点"
  - arrow: {from: [5, 11.6], to: [45, 11.6], heads: both}
  - text: "缓冲区"
    at: [25, 12.1]
  - text: "加入的滴定剂体积 (mL)"
    at: [45, -3.1]
caption: 用 HCl（SA，滴定剂）滴定 NH3（WB，被滴定物）
```

</div>
<div markdown>

$$\overset{\text{WB}}{\ce{NH3}} + \overset{\text{SA}}{\ce{H+}} \ce{->[stoic step]} \underset{\text{共轭酸}}{\ce{NH4+}}$$

- pH 起点呈碱性，随着加酸而下降。
- 在等当点之前，$\ce{NH3}$ 和 $\ce{NH4+}$ 构成缓冲溶液。
- **半等当点：** $\text{pOH} = \text{p}K_b$，即 $\ce{NH3}$ 的 pKb，所以 $\text{pH} = 14 - 4.74 = 9.26$。
- **等当点 pH < 7**（酸性，约 5–6）：剩下的是共轭酸 $\ce{NH4+}$。

</div>
</div>

如果把装置反过来（HCl 在锥形瓶中，$\ce{NH3}$ 在滴定管中），曲线就变成上升而不是下降，但等当点仍然是**酸性**的，因为无论哪种方式最后剩下的都是 $\ce{NH4Cl}$。

### 4. 弱碱 + 弱酸 {#4-weak-base-weak-acid}

$\ce{NH3}$ 是**被滴定物**，$\ce{CH3COOH}$ 是**滴定剂**。

<div class="cols" markdown>
<div markdown>

```graph
x: {min: 0, max: 90, ticks: [25, 50, 75]}
y: {label: pH, min: 0, max: 14, ticks: [2, 4, 6, 8, 10, 12]}
curves:
  - points: [[0, 11.13], [2, 10.63], [5, 10.21], [10, 9.86], [17, 9.55], [25, 9.26], [33, 8.97], [40, 8.66], [45, 8.3], [47, 8.06], [48, 7.88], [49, 7.57], [50, 7.0], [51, 6.44], [52, 6.14], [53, 5.96], [55, 5.74], [60, 5.44], [75, 5.04], [90, 4.84]]
annotations:
  - segment: {from: [0, 7], to: [50, 7]}
  - segment: {from: [50, 0], to: [50, 7]}
  - point: [50, 7]
    text: "等当点 (pH ≈ 7)"
  - text: "没有明显突跃"
    at: [72, 10.2]
  - text: "加入的滴定剂体积 (mL)"
    at: [45, -3.1]
caption: 用 CH3COOH（WA，滴定剂）滴定 NH3（WB，被滴定物）
```

</div>
<div markdown>

$$\overset{\text{WB}}{\ce{NH3}} + \overset{\text{WA}}{\ce{CH3COOH}} \ce{<=>} \ce{NH4+ + CH3COO-}$$

- pH **逐渐**变化——**没有高高的竖直突跃**。
- 这使得等当点很难看出，所以这里用指示剂没有意义。
- 这里**等当点 pH ≈ 7**，因为 $\ce{CH3COOH}$ 的 $K_a$ 和 $\ce{NH3}$ 的 $K_b$ 相等（$1.8\cdot10^{-5}$）。

</div>
</div>

### 等当点的 pH {#ph-at-the-equivalence-point}

在等当点 (equivalence point)，锥形瓶中只有**盐 + 水**，所以那里的 pH 就是该盐溶液的 pH（见[盐溶液是酸性、碱性还是中性？](buffers.md#is-the-salt-solution-acidic-basic-or-neutral)）。

!!! formula "等当点的 pH"
    | 滴定 | 等当点的 pH |
    |---|---|
    | SA + SB | $= 7$（中性） |
    | WA + SB | $> 7$（碱性） |
    | WB + SA | $< 7$（酸性） |

- **SA + SB：** 盐的离子（$\ce{Na+}$、$\ce{Cl-}$）不与 HOH 反应，所以溶液呈中性。
- **WA + SB：** 共轭碱（$\ce{CH3COO-}$）是弱碱。它从 HOH 夺取一个 $\ce{H+}$，留下 $\ce{OH-}$，所以溶液呈碱性。
- **WB + SA：** 共轭酸（$\ce{NH4+}$）是弱酸。它放出 $\ce{H+}$，所以溶液呈酸性。

弱酸的滴定终了时呈碱性；弱碱的滴定终了时呈酸性。 {.star}

!!! example "例题：弱酸滴定等当点的 pH"
    **题目：** 用 0.100 M NaOH 滴定 20.0 mL 0.100 M $\ce{CH3COOH}$（$K_a = 1.8\cdot10^{-5}$）。需要多少体积的 NaOH 才到达等当点？那里的 pH 是多少？

    **1. 净离子方程式**（化学计量步骤）。酸的物质的量：$0.0200\ \text{L}\cdot 0.100\ \frac{\text{mol}}{\text{L}} = 0.00200\ \text{mol}$。

    $$\overset{\text{WA}}{\ce{CH3COOH}} + \overset{\text{SB}}{\ce{OH-}} \ce{->[stoic step]} \ce{CH3COO- + HOH}$$

    | | $\ce{CH3COOH}$ | $\ce{OH-}$ | $\ce{CH3COO-}$ | $\ce{HOH}$ |
    |---|:-:|:-:|:-:|:-:|
    | **mol** | 0.00200 mol | 0.00200 mol | 0 | |
    | **剩余** | 0 | 0 | 0.00200 mol | |

    在等当点，$\ce{OH-}$ 的 mol = 酸的 mol，所以 NaOH 的体积为

    $$\frac{0.00200\ \cancel{\text{mol}}}{0.100\ \frac{\cancel{\text{mol}}}{\text{L}}} = 0.0200\ \text{L} = \boxed{20.0\ \text{mL}}$$

    **2. 结论陈述**——总体积 $= 20.0\ \text{mL} + 20.0\ \text{mL} = 0.0400\ \text{L}$：

    $$[\ce{CH3COO-}] = \frac{0.00200\ \text{mol}}{0.0400\ \text{L}} = 0.0500\,\text{M}$$

    **3. 判断 (ID)。** 只剩下共轭碱——它是**弱碱**，所以用 $K_b$：

    $$K_b = \frac{1\cdot10^{-14}}{K_a} = \frac{1\cdot10^{-14}}{1.8\cdot10^{-5}} = 5.56\cdot10^{-10}$$

    **4. 平衡步骤（RICE 表）。**

    $$\overset{\text{WB}}{\ce{CH3COO-}} \ce{<=>[HOH, EQ step][RICE table]} \ce{CH3COOH + OH-}$$

    ```rice
    style: compact
    R: "CH3COO- <=> CH3COOH + OH-"
    I: [0.0500M, "0", "0"]
    C: [-x, +x, +x]
    E: ["$0.0500 - x$", "$x$", "$x = [\\ce{OH-}]$"]
    ```

    $$K_b = 5.56\cdot10^{-10} = \frac{x^2}{0.0500 - x} \qquad x = 5.27\cdot10^{-6}\,\text{M} = [\ce{OH-}]$$

    $$\text{pOH} = -\log(5.27\cdot10^{-6}) = 5.28$$

    $$\text{pH} = 14 - 5.28 = \boxed{8.72} \;\Rightarrow\; \text{碱性} \ (> 7)$$

## 弱酸的滴定曲线（发生缓冲作用） {#titration-curve-for-a-weak-acid-buffering-happens}

弱酸的滴定有一个**缓冲区**，其中最有用的点是**半等当点 (half-equivalence point)**。下表沿曲线从左到右依次说明。

| 曲线区段 | 锥形瓶中有什么 | 如何求 pH |
|---|---|---|
| **起点**（0 mL） | 只有弱酸 | 用 $K_a$ 列 RICE 表（[pH、Kw、Ka 与 Kb](ph-ka-kb.md)） |
| **缓冲区** | WA + 它的共轭碱 = **缓冲溶液** | [亨德森–哈塞尔巴尔赫方程](buffers.md#hendersonhasselbalch-equation) |
| **半等当点** | $[\text{WA}] = [\text{C.B}]$ | $\text{pH} = \text{p}K_a$ |
| **等当点** | 只有共轭碱（盐）+ HOH | 用 $K_b$ 列 RICE 表 → pH $> 7$ |
| **等当点之后** | 强碱带来的过量 $\ce{OH-}$ | 剩余 $\ce{OH-}$ → pOH → pH |

弱酸和它的共轭碱合在一起构成缓冲溶液，所以缓冲作用一直持续到弱酸在等当点耗尽为止：

$$\underbrace{\overset{\text{WA}}{\boxed{\ce{HA}}}}_{\text{弱酸}} \ce{<=> H+ +} \underbrace{\boxed{\ce{A-}}}_{\text{WA 的共轭碱}} \qquad \text{WA} + \text{WA 的共轭碱} = \text{缓冲溶液}$$

### 由半等当点求 pKa {#finding-the-pka-from-the-half-equivalence-point}

下面的曲线是用 NaOH 滴定一种弱酸；等当点在 **20 mL**，所以半等当点在 **10 mL**。

```graph
x: {min: 0, max: 32, ticks: [[10, "10 mL"], [20, "20 mL"], [30, "30 mL"]]}
y: {label: pH, min: 0, max: 14, ticks: [2, [4.74, "pK_a"], 6, 8, 10, 12]}
curves:
  - points: [[0, 2.87], [1, 3.46], [2, 3.79], [5, 4.26], [8, 4.56], [10, 4.74], [12, 4.92], [15, 5.22], [17, 5.49], [18, 5.7], [19, 6.02], [19.5, 6.33], [19.8, 6.74], [20, 8.72], [20.2, 10.7], [20.5, 11.09], [21, 11.39], [22, 11.68], [25, 12.05], [30, 12.3], [32, 12.36]]
annotations:
  - segment: {from: [0, 4.74], to: [10, 4.74]}
  - segment: {from: [10, 0], to: [10, 4.74]}
  - segment: {from: [20, 0], to: [20, 8.72]}
  - point: [10, 4.74]
  - point: [20, 8.72]
    text: "等当点"
  - callout: {at: [11.5, 2.4], to: [10.4, 4.3]}
    text: "半等当点"
  - arrow: {from: [1.5, 6.7], to: [18.5, 6.7], heads: both}
  - text: "缓冲区"
    at: [10, 7.3]
  - text: "加入的 NaOH 体积 (mL)"
    at: [16, -3.1]
caption: "弱酸 (WA) 的滴定曲线：半等当点体积 = 10 mL，等当点体积 = 20 mL"
```

1. 找出**等当点的体积**——竖直突跃的中点（这里是 20 mL 碱）。
2. 除以 2，得到**半等当点的体积**（这里是 10 mL）。
3. 向上找到曲线，再横向读到 y 轴：**半等当点的 pH = 弱酸的 $\text{p}K_a$**。

!!! formula "半等当点的体积"
    $$\text{vol @ ½ EQ point} = \frac{\text{vol @ EQ point}}{2}$$

**为什么那里 pH = pKa。** 在半等当点，一半的弱酸已与 $\ce{OH-}$ 反应。例如，有 0.00200 mol HA，加入一半那么多的 $\ce{OH-}$：

| | $\ce{HA}$ (ER) | $\ce{OH-}$ (LR) | $\ce{A-}$ | $\ce{HOH}$ |
|---|:-:|:-:|:-:|:-:|
| **mol** | 0.00200 mol | 0.00100 mol | 0 | |
| **剩余** | 0.00100 mol | 0 | 0.00100 mol | |

剩下的弱酸和生成的共轭碱相等，所以[亨德森–哈塞尔巴尔赫方程](buffers.md#hendersonhasselbalch-equation)中的比值为 1：

$$\text{pH} = \text{p}K_a + \log\left(\frac{[\text{C.B}]}{[\text{WA}]}\right) = \text{p}K_a + \log\left(\frac{0.00100\ \text{mol}}{0.00100\ \text{mol}}\right) = \text{p}K_a + \underbrace{\log(1)}_{=\,0}$$

!!! formula "半等当点的 pH（弱酸）"
    $$\text{pH @ ½ EQ point} = \text{p}K_a \text{ of the WA}$$
    $$K_a = 10^{-\text{p}K_a} = 10^{-(\text{pH @ ½ EQ point})}$$

!!! example "例题：由滴定曲线求 pKa 和 Ka"
    **题目：** 在上面的曲线中，加入 10 mL NaOH 时 pH 为 4.74。求该弱酸的 $\text{p}K_a$ 和 $K_a$。

    **1. 等当点的体积**（竖直突跃的中点）：20 mL。

    **2. 半等当点的体积：**

    $$\frac{20\ \text{mL}}{2} = 10\ \text{mL}$$

    **3. 半等当点的 pH** = $\text{p}K_a$：

    $$\text{p}K_a = 4.74$$

    **4. $K_a$：**

    $$K_a = 10^{-\text{p}K_a} = 10^{-4.74} = \boxed{1.8\cdot10^{-5}}$$

    $\therefore$ 这种弱酸是醋酸 $\ce{CH3COOH}$（$K_a = 1.8\cdot10^{-5}$）。

### 弱碱的情况 {#weak-base-version}

对于用强酸滴定的**弱碱**（曲线 3），同样的思路给出 $\text{p}K_b$：在半等当点 $[\text{WB}] = [\text{C.A}]$。

!!! formula "半等当点的 pOH（弱碱）"
    $$\text{pOH @ ½ EQ point} = \text{p}K_b \text{ of the WB}$$
    $$\text{pH @ ½ EQ point} = 14 - \text{p}K_b$$

## 选择指示剂 {#choosing-an-indicator}

**指示剂 (indicator)** 本身就是一种弱酸（$\ce{HIn}$），它的酸式和共轭碱式**颜色不同**：

$$\underset{\text{颜色 1}}{\ce{HIn}} \ce{<=> H+ +} \underset{\text{颜色 2}}{\ce{In-}}$$

当 pH 接近它自身的 $\text{p}K_a$ 时，它就会变色。要让终点落在等当点上，应选择 **$\text{p}K_a$ 与等当点 pH 相匹配**的指示剂。

!!! formula "选择指示剂"
    $$\text{p}K_a \text{（指示剂）} \approx \text{pH @ EQ point}$$
    变色范围大约在 $\text{p}K_a \pm 1$。

| 指示剂 | $\text{p}K_a$（约） | 颜色变化 | 适用于 |
|---|:-:|---|---|
| 甲基红 (Methyl red) | 5.0 | 红 → 黄 | WB + SA（等当点 < 7） |
| 溴百里酚蓝 (Bromothymol blue) | 7.0 | 黄 → 蓝 | SA + SB（等当点 = 7） |
| 酚酞 (Phenolphthalein) | 9.3 | 无色 → 粉红 | WA + SB（等当点 > 7） |

强酸 + 强碱的竖直突跃非常高，以上任何一种指示剂都会在突跃上变色。弱碱 + 弱酸的曲线没有突跃，所以没有哪种指示剂好用。

## 易混点：等当点与半等当点 {#area-of-confusion-eq-point-vs-12-eq-point}

这两类问题都是从滴定曲线上读出一个 pH，并把它叫作"$\text{p}K_a$"，但它们用的是**不同的点**，求的是**不同的东西**：

| | **如何选择指示剂** | **求弱酸的 pKa** |
|---|---|---|
| 哪种曲线 | 任何滴定曲线 | 弱酸 (WA) 的滴定曲线（有缓冲作用） |
| 关键的点 | **等当点**（突跃的中点） | **半等当点** |
| 体积（x 轴） | vol @ EQ point | vol @ ½ EQ point $= \dfrac{\text{vol @ EQ point}}{2}$ |
| 读出的 pH（y 轴） | pH @ EQ point | pH @ ½ EQ point |
| 这个 pH 等于…… | **指示剂**的 $\text{p}K_a$ | **弱酸**的 $\text{p}K_a$ |
| 原因 | 指示剂在其 $\text{p}K_a$ 附近变色 | $[\text{WA}] = [\text{C.B}]$，且 $\log(1) = 0$ |

等当点 → 选择指示剂。半等当点 → 弱酸的 pKa。 {.star}
