---
title: 标准还原电势
unit: 6
description: 用标准还原电势计算电池电势 E°cell（两种方法）、氧化剂和还原剂、氧化能力，以及标准氢电极（E° = 0.00 V）。
sources:
  - {nb: "1", pages: "100, 104-106"}
  - {nb: "class-notes", pages: "116"}
dates: ["12/9/26"]
tags: [electrochemistry, standard reduction potential, cell potential, oxidizing agent, reducing agent, standard hydrogen electrode]
source_hash: 1955e5922486
---

## 还原电势的含义 {#what-a-reduction-potential-means}

**标准还原电势 (standard reduction potential)** ($E^{\circ}$) 衡量一种物质*想要电子*的程度。正值很大，
说明它很容易夺得电子（容易被还原）；负值很大，说明它更愿意把电子给出去。

**标准还原电势 (standard reduction potential)** ($E^{\circ}$)
:   写成还原反应的半反应的电压，在标准条件下（1 M、1 atm、25 °C）相对于标准氢电极（$E^{\circ} = 0.00\ V$）测得。

## 标准氢电极 {#the-standard-hydrogen-electrode}

电压总是两点之间的*差*，所以单个半反应无法单独测量。化学家选定一个半反应作为零点，其他所有半反应都和它比较：

!!! formula "标准氢电极 (SHE)"
    $$\ce{2H+ + 2e- -> H2(g)} \qquad E^{\circ} = 0.00\ V$$

    1 M $\ce{H+}$（来自强酸，如 $\ce{H2SO4}$），1 atm 的 $\ce{H2}$ 气体，铂电极。

```apparatus
parts:
  - type: beaker
    id: she
    style: cup
    fill: 0.6
    liquid: clear
    particles: [{text: "H^{+}", n: 4}, {text: "SO4^{2-}", n: 2, color: 2}]
labels:
  - {text: "2H^{+} + 2e^{-} → H2(g)", to: she.surface, side: right}
  - {text: "1 M 强酸 (H2SO4)", to: she.liquid, side: right}
caption: "氢半电池是零点：E° = 0.00 V"
```

**标准氢电极 (standard hydrogen electrode)** (SHE)
:   作为参比的半电池 $\ce{2H+ + 2e- -> H2(g)}$，其中 $\ce{H+}$ 为 1 M、$\ce{H2}$ 为 1 atm，它的还原电势规定为恰好 $0.00\ V$；其他所有标准还原电势都相对于它测得。

所以 $E^{\circ}$ 为正表示"比 $\ce{H+}$ 更善于夺得电子"，$E^{\circ}$ 为负表示"不如 $\ce{H+}$"。

## 标准还原电势表 {#standard-reduction-potential-table}

表中每个半反应都写成还原反应。下面是本单元用到的，从最会夺电子的（上）排到最不会夺电子的（下）：

| 半反应（还原） | $E^{\circ}$ (V) | |
|---|:-:|---|
| $\ce{Cl2(g) + 2e- -> 2Cl^-}$ | $+1.36$ | ↑ 越容易被还原 |
| $\ce{Br2(l) + 2e- -> 2Br^-}$ | $+1.07$ | |
| $\ce{Ag+ + e- -> Ag(s)}$ | $+0.80$ | |
| $\ce{O2(g) + 2H2O + 4e- -> 4OH^-}$ | $+0.40$ | |
| $\ce{Cu^2+ + 2e- -> Cu(s)}$ | $+0.34$ | |
| $\ce{2H+ + 2e- -> H2(g)}$ | $0.00$ | 参比 |
| $\ce{Fe^2+ + 2e- -> Fe(s)}$ | $-0.44$ | |
| $\ce{Zn^2+ + 2e- -> Zn(s)}$ | $-0.76$ | |
| $\ce{2H2O + 2e- -> H2(g) + 2OH^-}$ | $-0.83$ | |
| $\ce{Na+ + e- -> Na(s)}$ | $-2.71$ | ↓（金属）越容易被氧化 |

要把某一行当作氧化反应用，就倒过来读并改变符号：$\ce{Zn -> Zn^2+ + 2e-}$ 的**氧化电势 (oxidation potential)**
是 $+0.76\ V$。 {.star}

## 计算电池电势 {#calculating-the-cell-potential}

在电池中，还原电势**较高**的半反应赢得电子，成为阴极；另一个被迫逆向进行，成为阳极。根据手里的数值，
有两种等价的方法求 $E^{\circ}_{cell}$：

| | 方法 1 | 方法 2 |
|---|---|---|
| 适用于手里有… | 两个**还原**电势 | 阴极的还原电势和阳极的**氧化**电势 |
| 公式 | $E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode}$ | $E^{\circ}_{cell} = E^{\circ}_{cathode} + E^{\circ}_{anode}$ |

!!! formula memorize "电池电势（还原电势）"
    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode}$$

    $E^{\circ}_{cathode}$ 和 $E^{\circ}_{anode}$ 都是直接从表中查到的**还原**电势。

!!! formula "电池电势（阳极用氧化电势）"
    $$E^{\circ}_{cell} = E^{\circ}_{cathode} + E^{\circ}_{anode}$$

    $E^{\circ}_{cathode}$ 是**还原**电势；$E^{\circ}_{anode}$ 是阳极的**氧化**电势（把还原电势改变符号）。

方法 1 中的减法*就是*方法 2 中的变号——两者结果总是一致。 {.star}

!!! example "例题：Zn/Cu 电池，两种方法"
    还原电势：$\ce{Cu^2+/Cu} = +0.34\ V$，$\ce{Zn^2+/Zn} = -0.76\ V$。Cu 的值较高，所以 Cu 是阴极，Zn 是阳极。

    | 方法 1 | 方法 2 |
    |---|---|
    | $E^{\circ}_{cell} = \underbrace{0.34\ V}_{(Cu)} - \underbrace{(-0.76\ V)}_{(Zn)}$ | $E^{\circ}_{cell} = \underbrace{0.34\ V}_{(Cu)} + \underbrace{0.76\ V}_{(Zn,\ \text{氧化})}$ |
    | $E^{\circ}_{cell} = +1.10\ V$ | $E^{\circ}_{cell} = +1.10\ V$ |

    ∴ $E^{\circ}_{cell} > 0$：自发，是原电池。

| $E^{\circ}_{cell}$ | 反应… | 电池 |
|:-:|---|---|
| $> 0$（正） | 自发 | [原电池（伏打电池）](galvanic-cells.md#two-types-of-electrochemical-cells) |
| $< 0$（负） | 非自发（被迫进行） | [电解池](electrolysis.md) |

## 氧化剂和还原剂 {#oxidizing-and-reducing-agents}

这两个名称乍听像是反的：每种"剂"都是按照它*对另一种物质*所做的事命名的。

!!! example "例题：Fe + 2Ag⁺"
    $$\ce{Fe + 2Ag+ -> 2Ag(s) + Fe^2+}$$

    | | $\ce{Fe -> Fe^2+ + 2e-}$ | $\ce{Ag+ + e- -> Ag}$ |
    |---|---|---|
    | 它自身发生 | 氧化（阳极） | 还原（阴极） |
    | 它对另一方的作用 | 给 $\ce{Ag+}$ 提供被还原所需的电子 | 夺走 Fe 的电子，使 Fe 被氧化 |
    | 名称 | **还原剂 (reducing agent)** | **氧化剂 (oxidizing agent)** |
    | $E^{\circ}$（还原） | $-0.44\ V$ | $+0.80\ V$ |

    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = 0.80\ V - (-0.44\ V) = +1.24\ V$$

配平的方程式需要 $\ce{2Ag+}$，但银的电势仍是 $+0.80\ V$：**永远不要把 $E^{\circ}$ 乘以系数。**电势就像
温度——物质的量加倍，它并不加倍。 {.star}

另见[氧化剂和还原剂](../02-foundations-2/oxidation-numbers.md#oxidizing-reducing-agents)。

## 氧化能力 {#oxidizing-power}

物质在表中的位置说明它作为氧化剂或还原剂有多强。

| 在表中的位置 | 左边（得电子）是… | 右边（失电子）是… |
|---|---|---|
| 上部：$E^{\circ}$ 很正 | 强氧化剂（$\ce{Cl2}$、$\ce{Br2}$） | 弱还原剂（$\ce{Cl^-}$） |
| 下部：$E^{\circ}$ 很负 | 弱氧化剂（$\ce{Na+}$、$\ce{Zn^2+}$） | 强还原剂（Na、Zn） |

两种能力此消彼长：一种物质越善于夺得电子，它的伙伴就越不善于把电子给回去。

!!! example "例题：Cl₂ 与 Br₂"
    $\ce{Cl2}$：$+1.36\ V$；$\ce{Br2}$：$+1.07\ V$。

    - $\ce{Cl2}$ 的电势更正 → 它是**更强的氧化剂**。
    - $\ce{Br2}$ 是较弱的氧化剂，所以它的伙伴 $\ce{Br^-}$ 是这两种离子中较好的还原剂。
    - ∴ $\ce{Cl2}$ 能氧化 $\ce{Br^-}$：$\ce{Cl2 + 2Br^- -> 2Cl^- + Br2}$，$E^{\circ}_{cell} = 1.36\ V - 1.07\ V = +0.29\ V$。

值得注意的规律：

- **电负性大的元素**（卤素，位于周期表最右侧）强烈吸引电子：$E^{\circ}$ 很正，是强氧化剂。
- **第 1A 族金属**很容易给出电子：$E^{\circ}$ 很负，是表中最强的还原剂，与卤素正好相反。
