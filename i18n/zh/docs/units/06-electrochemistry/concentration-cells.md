---
title: 浓差电池
unit: 6
description: 浓差电池两边是同一个半反应、只是浓度不同——哪一边是阳极、为什么 E° = 0 电池却仍能工作、如何用能斯特方程，以及它什么时候停止。
sources:
  - {nb: "1", pages: "118"}
dates: ["12/14/26"]
tags: [electrochemistry, concentration cell, galvanic cell, Nernst equation, non-standard conditions]
source_hash: 7acfe893949a
---

## 同一种溶液，不同的浓度 {#same-solution-different-concentrations}

**浓差电池 (concentration cell)** 是一种原电池，两个半电池是*同一种*金属放在*同一种*溶液中——只是浓度不同。
例如，铜电极分别放在 $0.1M$ 和 $1M$ 的 $\ce{CuSO4}$ 中。

**浓差电池 (concentration cell)**
:   一种原电池，两个半电池含有相同的电极和相同的离子，但浓度不同；它一直工作到两边浓度相等为止。

两边是同一个半反应，所以

$$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = 0.34\ V - 0.34\ V = 0\ V$$

但电池仍然会产生电压，因为它**不是**标准条件：两边的浓度并不都是 $1M$。电压完全来自浓度的差别。 {.star}

## 哪一边是哪一极 {#which-side-is-which}

自然趋向于让浓度变得均匀，所以反应会使稀的一边变浓、浓的一边变稀。

| | 稀的一边（$0.1M$） | 浓的一边（$1M$） |
|---|---|---|
| 电极 | **阳极**（氧化） | **阴极**（还原） |
| 半反应 | $\ce{Cu(s) -> Cu^2+ + 2e-}$ | $\ce{Cu^2+ + 2e- -> Cu(s)}$ |
| $[\ce{Cu^2+}]$ | 增大（生成更多 $\ce{Cu^2+}$ 离子） | 减小 |
| 电极质量 | 减少 | 增加（析出铜） |

```apparatus
parts:
  - type: galvanic-cell
    left: "Cu（阳极）"
    right: "Cu（阴极）"
    left_liquid: clear
    left_particles: [{text: "Cu^{2+}", n: 2}]
    right_particles: [{text: "Cu^{2+}", n: 7}]
labels:
  - {text: 盐桥, to: galvanic-cell.bridge, side: right}
  - {text: "0.1 M CuSO4", to: galvanic-cell.left_liquid, side: bottom, offset: [50, 0]}
  - {text: "1 M CuSO4", to: galvanic-cell.right_liquid, side: bottom, offset: [-50, 0]}
caption: "浓差电池：电子从稀的一边流向浓的一边"
```

电子沿导线从稀的一边流向浓的一边，盐桥照常平衡电荷。 {.star}

## 用能斯特方程求电池电势 {#cell-potential-from-the-nernst-equation}

由于 $E^{\circ}_{cell} = 0$，全部电压都由[能斯特方程](free-energy-cell-potential.md#nernst-equation)给出。
总反应只是把 $\ce{Cu^2+}$ 从浓的一边"搬"到稀的一边：

$$\ce{Cu^2+}(1M,\ \text{阴极}) \ce{->} \ce{Cu^2+}(0.1M,\ \text{阳极}) \qquad Q = \frac{[\ce{Cu^2+}]_{anode}}{[\ce{Cu^2+}]_{cathode}}$$

!!! formula "浓差电池的电势（298 K）"
    $$E_{cell} = 0 - \frac{0.0592\ V}{n}\cdot\log\left(\frac{[\ ]_{dilute}}{[\ ]_{concentrated}}\right)$$

    $E^{\circ}_{cell} = 0$；$n$ = 半反应中的 mol e⁻。比值小于 1，所以对数为负，$E_{cell}$ 为正。

!!! example "例题：Cu 分别放在 0.1 M 和 1 M CuSO₄ 中"
    $n = 2$（$\ce{Cu^2+ + 2e- -> Cu}$），$[\ ]_{dilute} = 0.1M$，$[\ ]_{concentrated} = 1M$。

    $$
    \begin{aligned}
    E_{cell} &= 0 - \frac{0.0592\ V}{2}\cdot\log\left(\frac{0.1\ \cancel{M}}{1\ \cancel{M}}\right) \\
    &= -(0.0296\ V)\cdot(-1) \\
    &= \boxed{+0.0296\ V}
    \end{aligned}
    $$

    ∴ 为正：自发，但电压比用两种不同金属组成的电池小得多。

## 它什么时候停止？ {#when-does-it-stop}

电池工作时，稀的一边变浓，浓的一边变稀。电池一直工作到两边的 $[\ce{Cu^2+}]$ 相等：这时 $Q = 1$，
$\log(Q) = 0$，$E_{cell} = 0$。电池就没电了。

## 生物体中的浓差电池 {#concentration-cells-in-biology}

活细胞也利用同样的原理。神经细胞在细胞膜内外保持不同浓度的离子（如 $\ce{Na+}$ 和 $\ce{K+}$），这种浓度差
产生了传递神经信号的微小电压。
