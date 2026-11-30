---
title: 自发性与熵
unit: 5
description: 自发过程与非自发过程、熵 (S) 作为分子混乱度的量度、热力学第二定律 (ΔSuniverse > 0)、第三定律（0 K 时完美晶体的 S = 0），以及哪些因素使熵增大。
sources:
  - {nb: "1", pages: "94-97"}
  - {nb: "class-notes", pages: "105, 107-109, 114-115"}
dates: ["11/16/26", "11/17/26", "11/18/26"]
tags: [entropy, spontaneous, non-spontaneous, second law, third law, ΔS, Boltzmann, disorder, molar entropy]
source_hash: 0e4943dfdce2
---

## 词汇：自发 / 非自发 {#vocabulary-spontaneous-non-spontaneous}

有些过程会自己发生；而它们的逆过程需要外界推一把。

**自发过程 (spontaneous process)**
:   在环境不对体系做功的情况下就能发生的过程。一个过程的自然方向，就是它“自发地”或“自己”发生的方向，
    不需要任何形式的外界帮助。

**非自发过程 (non-spontaneous process)**
:   自发过程的逆过程：如果一个过程能从状态 A 自发地进行到状态 B，那么其逆过程（从状态 B 到状态 A）
    就是非自发的。它只有在外界帮助下（例如由外部来源提供能量）才能发生。

| | 反应 |
|---|---|
| **自发** | $\ce{C6H12O6(s) + 6O2(g) ->[{natural}][{process in a human body}] 6CO2(g) + 6H2O(l)}$（葡萄糖） |
| **非自发** | $\ce{6CO2 + 6H2O ->[{sunlight}][{ext. source}] C6H12O6 + 6O2}$（光合作用，即相反的反应） |

葡萄糖的氧化是在我们体内发生的燃烧反应：葡萄糖自发地被氧化，为维持生命提供所需的能量。它的逆反应——
光合作用——只有在太阳提供足够能量时才会在植物体内发生。因此，这个逆反应是非自发的。

在积雪山坡上的滑雪者也是同样的道理：向山下滑是自己就会发生的（自发），但要回到山上就得坐缆车（非自发）。

## 自发反应可以放热，也可以吸热 {#spontaneous-reactions-can-be-exo-or-endothermic}

一个反应不一定要放热才能自发。下面三个过程都会自己发生，但没有一个是放热的：

| 过程 | $\Delta H^{\circ}$ | 自发吗？ |
|---|---|---|
| i) 溶解一种可溶于水的盐：$\ce{NaCl(s) ->[H2O] Na+(aq) + Cl-(aq)}$ | $+3.9\ kJ$（吸热） | 是 |
| ii) $\ce{PCl5}$ 在气相中分解：$\ce{PCl5(g) -> PCl3(g) + Cl2(g)}$ | $+87.9\ kJ$（吸热） | 是，在高温下 |
| iii) 在低压下混合两种互不反应的气体：$\ce{CH4}_{(g,\,pure)} + \ce{H2}_{(g,\,pure)} \longrightarrow \ce{CH4}_{(g,\,mixed)} + \ce{H2}_{(g,\,mixed)}$ | $0$ | 是 |

在 iii) 中，混合改变了分子所处的环境。但是，由于气体在低压下表现为理想气体，分子间相互作用可以忽略。
因此，分子在纯净状态和混合状态下的能量相同（$\Delta E = 0$ 且 $\Delta H = 0$），但气体的混合仍然是自发的。

!!! note "要点"
    在所有情况下，过程的自发方向就是**总体混乱度增加**的方向。

**熵 (entropy)** ($S$)
:   衡量体系分子混乱程度的热力学性质。

## 热力学第二定律 {#second-law-of-thermodynamics}

**热力学第二定律 (second law of thermodynamics)**
:   当一个过程使体系加环境的总熵增加时，该过程是自发的。

用数学形式表示，第二定律为：

!!! formula "第二定律"
    $$\Delta S_{universe} > 0 \qquad (\text{自发})$$

    $\Delta S_{universe} = \Delta S^{\circ}_{RXN} + \Delta S_{surrounding}$。

    平衡时 $\Delta S_{universe} = 0$；$\Delta S_{universe} < 0$ 时不自发。

[吉布斯自由能](gibbs-free-energy.md#grxn-and-the-2nd-law)把这三种情况变成了用 $\Delta G^{\circ}_{RXN}$
来判断的方法。

**体系**的熵变就是反应熵，可以由数据表中的标准熵 ($S^{\circ}$) 求出：

!!! formula "反应熵 (ΔS°RXN)"
    $$\Delta S^{\circ}_{RXN} = \Sigma S^{\circ}_{P} - \Sigma S^{\circ}_{R}$$

    每个 $S^{\circ}$ 都要乘以它在配平方程式中的系数。$S^{\circ}$ 的单位：
    $J\cdot K^{-1}\cdot mol^{-1}$。

单质的熵不为零！为零的是焓！ {.star}

处于稳定标准状态的单质，其 [$\Delta H_f^{\circ} = 0$](enthalpy.md#method-2-standard-enthalpy-of-formation)，
但它的 $S^{\circ}$ 仍然有数值，所以单质也要算进 $\Sigma S^{\circ}$ 中。

**环境**的熵变来自环境得到或失去的热：

!!! formula memorize "环境的熵——一定要记住！！！"
    $$\Delta S_{surrounding} = \frac{q_{surrounding}}{T}$$

在恒压下，环境得到的热就是反应失去的热：
$q_{surrounding} = -q_{RXN} = -\Delta H^{\circ}_{RXN}$。因此：

!!! formula "由 ΔH°RXN 求 ΔSsurrounding"
    $$\Delta S_{surrounding} = \frac{-q_{RXN}}{T} = \frac{-\Delta H^{\circ}_{RXN}}{T} = \frac{-[\Sigma H^{\circ}_{P} - \Sigma H^{\circ}_{R}]}{T}$$

    $T$ 以 K 为单位。

放热反应 ($\Delta H < 0$) 使环境变热，所以环境的熵增大。

## 热力学第三定律 {#third-law-of-thermodynamics}

### 熵与玻尔兹曼公式 {#entropy-and-the-boltzmann-formula}

**玻尔兹曼方程 (Boltzmann equation)** 指出：

!!! formula "玻尔兹曼方程"
    $$S = k \cdot \ln(W)$$

    - $S$ = 体系的熵
    - $k$ = 玻尔兹曼常数，即气体常数与阿伏伽德罗常数之比：$k = \dfrac{R}{N_a}$
    - $\ln$ = 自然对数
    - $W$ = 在不改变体系能量的前提下，体系中的原子、离子或分子可能的排列方式数目

### 0 K 时的完美晶体 {#a-perfect-crystal-at-0-k}

例如，考虑 0 K 时的 $\ce{CCl4}$ 晶体。该晶体是由 $\ce{CCl4}$ 分子构成的三维周期性排列：

```lewis
items:
  - id: crystal
    molecule:
      atoms:
        A1: {el: CCl4, at: [0, 0]}
        A2: {el: CCl4, at: [2.4, 0]}
        A3: {el: CCl4, at: [2.4, 2.2]}
        A4: {el: CCl4, at: [0, 2.2]}
        B1: {el: CCl4, at: [1.1, -1]}
        B2: {el: CCl4, at: [3.5, -1]}
        B3: {el: CCl4, at: [3.5, 1.2]}
        B4: {el: CCl4, at: [1.1, 1.2]}
      bonds: [[A1, A2], [A2, A3], [A3, A4], [A4, A1], [B1, B2], [B2, B3], [B3, B4], [B4, B1],
              [A1, B1], [A2, B2], [A3, B3], [A4, B4]]
    label: "只有一种排列方式：W = 1"
caption: 0 K 时的 CCl4 晶体
```

在 0 K 时，晶体的排列极其有序，其组成粒子只有**一种**排列方式。任意两个 $\ce{CCl4}$ 分子交换位置后，
晶体仍然完全相同，因为 $\ce{CCl4}$ 分子彼此无法区分。因此，$W = 1$，$S = k \cdot \ln(1) = 0$：

**热力学第三定律 (third law of thermodynamics)**
:   在 0 K 时，排列完全有序的晶体固体的熵等于 0。

!!! formula "第三定律"
    $$S = 0 \quad\text{对排列完全有序的晶体，温度为 } 0\ K$$

## 影响熵的因素 {#what-affects-entropy}

**总结：**

| 晶体（固态） | | 液态 | | 气态 |
|:-:|:-:|:-:|:-:|:-:|
| 晶体的有序度 | $>$ | 液体的有序度 | $\gg$ | 气体的有序度 |
| 固体的熵 | $<$ | 液体的熵 | $\ll$ | 气体的熵 |

!!! formula "各相的熵"
    $$S_{solid} < S_{liquid} \ll S_{gas}$$

物质的熵还随以下因素变化：

| 因素 | 熵更高的情况…… |
|---|---|
| 1. 物质的量 | 物质更多（摩尔数更多） |
| 2. 温度 | 温度更高（$W$ 更大） |
| 3. 压强（恒温下） | 压强更低（$W$ 更大） |
| 4. 物质的结构 | 原子或分子更大 |

### 1. 物质的量 {#1-amount-of-matter}

**摩尔熵 (molar entropy)** ($S_m$)
:   一摩尔物质的熵。

如果一种物质有 $n$ 摩尔，它的熵为：

!!! formula "由摩尔熵求熵"
    $$S = n\cdot S_m$$

### 2. 温度 {#2-temperature}

物质被加热时，它的粒子（原子、分子或离子）所具有的能量、运动方式和位置的范围都会变大。因此，温度升高时，
物质的粒子可以有更多样的排列方式（$W$ 更大）。结果是：**纯物质的熵总是随温度升高而增大。**

下面两张图加热的是同一种物质。荣誉化学 (Honors Chemistry) 中学过的加热曲线显示，在相变过程中温度保持不变。
熵则正好相反：它在同一相内缓慢上升，而在熔点和沸点处**跃升**，其中沸点处的跃升最大。

<div class="cols" markdown>
<div markdown>

```graph
size: [260, 200]
x: {label: 热, min: 0, max: 10}
y: {label: "t (°C)", min: 0, max: 10}
axes: arrows
curves:
  - {points: [[0, 0], [2.6, 3.6], [5, 3.6], [7, 7], [8.4, 7], [9.8, 9.6]], smooth: false, label_at: none, color: 1}
  - {points: [[0, 3.6], [2.6, 3.6]], smooth: false, style: dashed, label_at: none, color: ink}
  - {points: [[0, 7], [7, 7]], smooth: false, style: dashed, label_at: none, color: ink}
annotations:
  - {text: "t_{m}", at: [0.6, 4.3]}
  - {text: "t_{b}", at: [0.6, 7.7]}
  - {text: S, at: [1.9, 1.6]}
  - {text: L, at: [5.2, 5.8]}
  - {text: G, at: [8.2, 9]}
caption: 加热曲线
```

</div>
<div markdown>

```graph
size: [260, 200]
x: {label: T (K), min: 0, max: 10}
y: {label: "S（熵）", min: 0, max: 10}
axes: arrows
curves:
  - {points: [[0, 0], [3, 2], [3, 4.4], [6.4, 5.6], [6.4, 9.2], [9.6, 9.8]], smooth: false, label_at: none, color: 1}
  - {points: [[3, 0], [3, 2]], smooth: false, style: dashed, label_at: none, color: ink}
  - {points: [[6.4, 0], [6.4, 5.6]], smooth: false, style: dashed, label_at: none, color: ink}
annotations:
  - {text: "t_{m}", at: [3.4, 0.7]}
  - {text: "t_{b}", at: [6.8, 0.7]}
  - {text: S, at: [1.1, 2.3]}
  - {text: L, at: [4.5, 6]}
  - {text: G, at: [8, 10]}
  - callout: {at: [8.3, 7.2], to: [6.5, 7.2]}
    text: 大幅跃升
caption: 熵与温度
```

</div>
</div>

| 符号 | 含义 |
|:-:|---|
| S、L、G（曲线上） | 固体 (solid)、液体 (liquid)、气体 (gas) |
| $t_m$ | 熔点温度 |
| $t_b$ | 沸点温度 |

### 3. 压强 {#3-pressure}

在恒温下压缩一种物质时，它的体积会减小（对于气体即波义耳定律 (Boyle's law)）。因此，增大压强会使该物质的
粒子可以占据的位置数目减少，从而使这些粒子可能的排列方式数目减少（$W$ 更小）。

因此，**在恒温下，增大压强会使熵降低。**

### 4. 物质的结构 {#4-structure-of-matter}

物质的熵随其组成粒子的大小增大而增大。

**同族向下**：考虑第 2 族金属 $\ce{Be(s)}$、$\ce{Mg(s)}$、$\ce{Ca(s)}$、$\ce{Sr(s)}$、
$\ce{Ba(s)}$ 在 25 °C、1 atm 下的情况。它们的摩尔熵依次为：

$$9.5 < 32.7 < 41.6 < 54.4 < 62.5\ (J\cdot K^{-1}\cdot mol^{-1})$$

因此，在同一族中，摩尔熵从上到下增大。

**分子大小**：再考虑气体 $\ce{CH4(g)}$、$\ce{C2H6(g)}$、$\ce{C3H8(g)}$、
$\ce{C4H10(g)}$、$\ce{C5H12(g)}$ 在 25 °C、1 atm 下的情况。它们的摩尔熵依次为：

$$186.3 < 229.6 < 270.2 < 310.1 < 349.0\ (J\cdot K^{-1}\cdot mol^{-1})$$

分子的摩尔熵随分子大小增大而增大，因为较大的分子有更多的化学键，比较小的分子能以更多的方式储存能量。
