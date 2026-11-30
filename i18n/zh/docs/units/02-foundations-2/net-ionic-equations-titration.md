---
title: 净离子方程式与滴定
unit: 2
description: 参与反应的离子与旁观离子、书写净离子方程式的步骤（强酸／弱酸 + 碱、沉淀反应），以及滴定和其中的摩尔比。
sources:
  - {nb: "1", pages: "18, 22"}
  - {nb: "class-notes", pages: "9, 14, 19, 21, 93-94, 96"}
dates: ["9/2/26", "9/8/26"]
tags: [net ionic equations, spectator ions, titration, precipitation]
source_hash: 91d0bec3c88d
---

## 参与反应的离子与旁观离子 {#reactive-vs-spectator-ions}

离子化合物在溶液中反应时，只有一部分离子真正参与了反应。

**参与反应的离子 (reactive ions)**
:   在反应中起作用的离子。在酸中（尤其是强酸），$\ce{H+}$ 就是参与反应的离子。

**旁观离子 (spectator ions)**
:   不参与反应的离子。**IA 族金属离子总是旁观离子。**

**净离子方程式 (net ionic equation)** 只保留参与反应的离子，把旁观离子去掉。

净离子方程式的基础就是背熟[溶解度表](solubility-rules.md)！ {.star}

## 书写净离子方程式的步骤 {#steps-to-write-a-net-ionic-equation}

每个净离子方程式 (NIE) 都用同样的方法写出，从完整的分子方程式开始。

1. 写出配平的**分子方程式 (molecular equation)**（交换搭档来预测产物）。给每种酸和碱都标上：SA、SB、WA、WB。
2. 写出**完全离子方程式 (complete ionic equation)**：只把在水中真正以离子形式存在的物质拆成离子（见下表）。
3. **划掉**旁观离子，也就是在两边都原样出现的离子。
4. 如果所有系数有公因数，就**约简**系数。

| 拆成离子吗？ | 哪些物质 | 例子 |
|---|---|---|
| **拆** | 强酸 (SA) | $\ce{HCl -> H+ + Cl-}$ |
| **拆** | 强碱 (SB) | $\ce{KOH -> K+ + OH-}$ |
| **拆** | 可溶的离子化合物 (aq) | $\ce{NaCl(aq) -> Na+ + Cl-}$ |
| **不拆**，保持整体 | 弱酸 (WA) | $\ce{HF}$, $\ce{CH3COOH}$ |
| **不拆**，保持整体 | 分子化合物，包括弱碱 (WB) | $\ce{NH3}$, $\ce{CH3NH2}$ |
| **不拆**，保持整体 | 水 | $\ce{HOH}$ |
| **不拆**，保持整体 | 固体和沉淀 (s)、气体 (g) | $\ce{CaCO3(s)}$, $\ce{CO2(g)}$ |

## 净离子方程式：酸 + 碱 {#net-ionic-equation-acid-base}

强酸遇到强碱时，除了水以外所有物质都拆成离子，所以最后只剩下 $\ce{H+}$ 和 $\ce{OH-}$。

!!! example "例题：NaOH + HCl"
    $$\ce{NaOH(aq) + HCl -> NaCl(aq) + H2O}$$

    $\ce{Na+}$（IA 族金属）和 $\ce{Cl-}$ 是旁观离子，所以净离子方程式中只剩下 $\ce{OH-}$ 和 $\ce{H+}$。

!!! formula "净离子方程式：强酸 + 强碱"
    $$\ce{OH- + H+ -> H2O}$$

!!! example "例题：H₂SO₄ + KOH（约简系数）"
    **a) 分子方程式**

    $$\underset{\text{SA}}{\ce{H2SO4}} + \underset{\text{SB}}{\ce{2KOH}} \rightarrow \ce{K2SO4 + 2HOH}$$

    **完全离子方程式。** 除了水以外所有物质都拆成离子。$\ce{K+}$（IA 族）和 $\ce{(SO4)^2-}$ 是旁观离子：

    $$\ce{2H+} + \cancel{\ce{(SO4)^2-}} + \cancel{\ce{2K+}} + \ce{2OH-} \rightarrow \cancel{\ce{2K+}} + \cancel{\ce{(SO4)^2-}} + \ce{2H2O}$$

    **b) NIE**

    $$\ce{2H+ + 2OH- -> 2H2O}$$

    所有系数都有公因数 2，所以约简为：
    $\overset{\checkmark}{\ce{H+ + OH- -> H2O}}$，与所有强酸 + 强碱的 NIE 相同。

### 弱酸 + 强碱 {#weak-acid-strong-base}

**弱酸 (weak acid)** 只部分电离，所以在 NIE 中它以分子形式保持整体。只有强碱提供的 $\ce{OH-}$ 与它反应。

!!! formula "净离子方程式：弱酸 + 强碱"
    $$\ce{HF + OH- -> F- + H2O}$$

    例如 HF + NaOH：HF 保持整体，$\ce{Na+}$ 是旁观离子。

!!! example "例题：HF + Sr(OH)₂"
    $$\underset{\text{WA}}{\ce{2HF}} + \underset{\text{SB}}{\ce{Sr(OH)2}} \rightarrow \ce{SrF2 + 2HOH}$$

    - HF 是**弱酸**，所以保持整体。
    - $\ce{Sr(OH)2}$ 是**强碱**（Sr 是重金属），所以拆成 $\ce{Sr^2+ + 2OH-}$。
    - $\ce{SrF2}$ **难溶**（和 $\ce{CaF2}$ 一样），所以作为固体保持整体。

    $$\ce{2HF + Sr^2+ + 2OH- -> SrF2(s) + 2H2O}$$

    没有任何物质在两边原样出现，所以没有旁观离子，这已经就是 NIE 了。如果氟化物仍然溶解（比如与 NaOH 或 KOH 反应时），金属离子就是旁观离子，NIE 就会化简为 $\ce{HF + OH- -> F- + H2O}$。

弱碱也是同样的道理：胺保持整体，并夺取强酸中的 $\ce{H+}$（见[胺 + 强酸](nitrogen-bases-ammonia.md#amine-strong-acid)）。

## 净离子方程式：沉淀反应 {#net-ionic-equation-precipitation}

当两种离子溶液混合、交换搭档后生成难溶固体时，净离子方程式只写出构成该固体的离子。这里是碳酸钠溶液与氯化钙溶液的反应。

| 化合物 | 化学式 | 离子 |
|---|---|---|
| 碳酸钠 | $\ce{Na2CO3}$ | $\ce{Na^{+1}}\ \ce{(CO3)^{-2}}$ |
| 氯化钙 | $\ce{CaCl2}$ | $\ce{Ca^{+2}}\ \ce{Cl^{-1}}$ |

交换搭档后得到 $\ce{Ca^2+}\ \ce{(CO3)^2-}$ 和 $\ce{Na^{+1}}\ \ce{Cl^{-1}}$。

!!! formula "沉淀反应：Na₂CO₃ + CaCl₂（分子方程式）"
    $$\ce{Na2CO3(aq) + CaCl2(aq) -> CaCO3(s) + 2NaCl(aq)}$$

<div class="cols ruled" markdown>
<div markdown>
**净离子方程式：划掉旁观离子**

$$\cancel{\ce{2Na+}} + \ce{(CO3)^2-} + \ce{Ca^2+} + \cancel{\ce{2Cl-}}$$
$$\downarrow$$
$$\ce{CaCO3(s)} + \cancel{\ce{2Na+}} + \cancel{\ce{2Cl-}}$$

</div>
<div markdown>
$\ce{Na+}$ 和 $\ce{Cl-}$ 是旁观离子，所以净离子方程式是：

!!! formula "净离子方程式：CaCO₃ 沉淀"
    $$\ce{Ca^2+ + (CO3)^2- -> CaCO3(s)}$$

</div>
</div>

哪种产物是固体由溶解度表决定。这里 $\ce{CaCO3}$ 难溶，因为 $\ce{(CO3)^2-}$ 只有与 1A 族和 $\ce{(NH4)+}$ 结合时才可溶，而 NaCl 是可溶的。

!!! example "例题：AgNO₃ + NaCl"
    $$\ce{AgNO3(aq) + NaCl(aq) -> AgCl(s) + NaNO3(aq)}$$

    交换搭档后得到 **AgCl**，它难溶（$\ce{Cl-}$ 可溶，但与 $\ce{Ag+}$、$\ce{Pb^2+}$、$\ce{Hg2^2+}$ 结合时*除外*），以及 **$\ce{NaNO3}$**，它可溶（硝酸盐和 1A 族）。

    $$\ce{Ag+} + \cancel{\ce{(NO3)-}} + \cancel{\ce{Na+}} + \ce{Cl-} \rightarrow \ce{AgCl(s)} + \cancel{\ce{Na+}} + \cancel{\ce{(NO3)-}}$$

!!! formula "净离子方程式：AgCl 沉淀"
    $$\ce{Ag+ + Cl- -> AgCl(s)}$$

## 滴定 {#titration}

在**滴定 (titration)** 中，碱 (NaOH) 从滴定管滴入锥形瓶中的酸和指示剂里，直到达到**等当点 (equivalence point)**。浓度用物质的量浓度表示。

!!! formula "物质的量浓度 (Molar)"
    $$\text{Molar} = \text{Molarity} = \frac{\text{mol}}{\text{L}}$$

<div class="cols" markdown>
<div markdown>

!!! formula "滴定：H₂SO₄ + NaOH"
    $$\ce{H2SO4 + 2NaOH -> Na2SO4 + 2H2O}$$

**摩尔比是 1 : 2**：1 摩尔酸和 2 摩尔碱恰好达到等当点。

</div>
<div markdown>

```apparatus
parts:
  - {type: titration, id: t, flask_liquid: clear, burette_liquid: clear}
labels:
  - {text: NaOH, to: t.titrant, side: right}
  - {text: 指示剂, to: t.solution, side: left, arrow: true}
  - {text: 酸, to: t.solution, side: right}
caption: 滴定——碱 (NaOH) 在滴定管中，酸 + 指示剂在锥形瓶中
```

</div>
</div>

### 滴定计算 {#titration-calculations}

滴定题就是用物质的量浓度做的化学计量 (stoichiometry)：先把已知溶液换算成摩尔，用摩尔比换算到另一种物质，再把摩尔换算回未知的体积（或物质的量浓度）。

!!! formula "滴定换算链（M · L → mol → 摩尔比 → L）"
    $$\text{mol B} = M_B\cdot \text{L}_B \xrightarrow{\ \text{摩尔比}\ } \text{mol A} \xrightarrow{\ \div\, M_A\ } \text{L}_A = \frac{\text{mol A}}{M_A}$$

!!! example "例题：H₃PO₄ + LiOH，求所需酸的体积"
    **题目：** 多少 mL 的 $7.48\cdot10^{-2}$ M $\ce{H3PO4}$ 能与 0.115 L 0.244 M 的 LiOH 完全反应？

    $$\ce{H3PO4 + 3LiOH -> Li3PO4 + 3H2O}$$

    | | $\ce{H3PO4}$ | $\ce{3LiOH}$ |
    |---|:-:|:-:|
    | **L** | ? L (mL) | 0.115 L |
    | **M** | $7.48\cdot10^{-2}$ M | 0.244 M |
    | **mol** | ? | $0.115\ \cancel{\text{L}}\cdot 0.244\ \dfrac{\text{mol}}{\cancel{\text{L}}} = 0.02806\ \text{mol}$ |

    **摩尔比**（1 $\ce{H3PO4}$ : 3 LiOH）：

    $$\text{mol}\ \ce{H3PO4} = \frac{0.02806\ \text{mol}}{3} = 0.009353\ \text{mol}\ \ce{H3PO4}$$

    **酸的体积：**

    $$\text{L}_{\ce{H3PO4}} = \frac{\text{mol}}{M} = \frac{0.009353\ \cancel{\text{mol}}}{7.48\cdot10^{-2}\ \frac{\cancel{\text{mol}}}{\text{L}}} = 0.125\ \text{L} = \boxed{125\ \text{mL}}$$
