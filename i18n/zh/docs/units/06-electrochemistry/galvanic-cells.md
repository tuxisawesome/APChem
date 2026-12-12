---
title: 原电池（伏打电池）
unit: 6
description: 原电池（伏打电池）如何把自发的氧化还原反应变成电流——Zn/Cu 电池、阳极和阴极、盐桥、活性电极与惰性电极，以及电池符号。
sources:
  - {nb: "1", pages: "99-104, 109"}
  - {nb: "class-notes", pages: "116-117"}
dates: ["12/9/26"]
tags: [electrochemistry, galvanic cell, voltaic cell, anode, cathode, salt bridge, cell notation, redox]
source_hash: dca5ec8079b5
---

!!! objective "学生能够"
    - 通过计算电池电势 $E^{\circ}_{cell}$ 判断氧化还原反应是自发还是非自发，从而区分两种电化学电池。
    - 讨论原电池/伏打电池与电解池的区别，并根据[标准还原电势表](reduction-potentials.md#standard-reduction-potential-table)
      为"哪个电极发生氧化、哪个电极发生还原"的预测提供依据。

!!! teacher "Ms. Boppana"
    "Some of you work hard, some of you hardly work."

## 核心思想 {#the-big-idea}

在每个氧化还原反应中，电子都从被氧化的物质转移到被还原的物质。如果两种物质直接接触，电子会直接跳过去，
能量以热的形式散失。**电化学电池 (electrochemical cell)** 把两个半反应分开，让电子改为通过导线移动——而
导线中的电子流就是电流。

电化学建立在氧化还原的基础上，所以先复习这些内容：

- [氧化与还原](../02-foundations-2/oxidation-numbers.md#oxidation-vs-reduction)和
  [氧化数](../02-foundations-2/oxidation-numbers.md)
- 在酸性和碱性溶液中配平[半反应](../02-foundations-2/balancing-redox.md#half-reactions)和
  [氧化还原反应](../02-foundations-2/balancing-redox.md)

## 两种电化学电池 {#two-types-of-electrochemical-cells}

每个电池都属于这两种之一，$E^{\circ}_{cell}$ 的正负告诉你是哪一种。

| | 原电池（伏打电池） | 电解池 |
|---|---|---|
| $E^{\circ}_{cell}$ | 正 ($> 0$) | 负 ($< 0$) |
| 反应 | 自发 | 非自发（被迫进行） |
| 能量 | 化学能 → 电能（它本身*就是*电池） | 电能 → 化学能（它*需要*电源） |
| 例子 | Zn/Cu 电池，$E^{\circ}_{cell} = +1.10\ V$ | [电解水](electrolysis.md#electrolysis-of-water)，$E^{\circ}_{cell} = -1.23\ V$ |

**原电池 (galvanic cell)**（伏打电池 (voltaic cell)）
:   一种电化学电池，其中自发的氧化还原反应（$E^{\circ}_{cell} > 0$）产生电流。

**电解池 (electrolytic cell)**
:   一种电化学电池，其中由电源迫使非自发的氧化还原反应（$E^{\circ}_{cell} < 0$）发生。

## 阳极和阴极 {#anode-and-cathode}

两个电极按照在其上发生的反应来命名，*两种*电池都一样。

**阳极 (anode)**
:   发生氧化的电极，电子在这里离开电池中的化学反应。

**阴极 (cathode)**
:   发生还原的电极，电子在这里被消耗。

<div class="mnemonic" markdown>

| 电极 | 反应 | 记忆窍门 |
|---|---|---|
| **A**node（阳极） | **O**xidation（氧化） | 英文都以元音开头 |
| **C**athode（阴极） | **R**eduction（还原） | 英文都以辅音开头 |

</div>

电子总是沿导线**从阳极流向阴极**。 {.star}

## Zn/Cu 电池 {#the-zncu-cell}

最经典的原电池使用锌金属和铜(II) 离子：

$$\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$$

拆成半反应就能看出谁给出电子、谁接受电子：

| | 阳极（氧化） | 阴极（还原） |
|---|---|---|
| 半反应 | $\ce{Zn(s) -> Zn^2+(aq) + 2e-}$ | $\ce{Cu^2+(aq) + 2e- -> Cu(s)}$ |
| 还原电势 | $E^{\circ} = -0.76\ V$ | $E^{\circ} = +0.34\ V$ |
| 看到的现象 | 锌棒变轻 | 铜镀在铜棒上 |

$\ce{Cu^2+}$ 的还原电势更正，所以被还原的是它，Zn 只能被氧化。用[标准还原电势](reduction-potentials.md#calculating-the-cell-potential)
一页里的方法：

$$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = 0.34\ V - (-0.76\ V) = +1.10\ V$$

∴ 反应是自发的：这是一个原电池。

还原电势表只列出还原反应。要用于阳极，就把半反应反过来，**并且**把电势的符号反过来（得到氧化电势）。
College Board 很狡猾——一定要看清题目给的是氧化电势还是还原电势。 {.star}

## 组装电池 {#building-the-cell}

Zn 和 $\ce{Cu^2+}$ 不能放在同一个烧杯里——铜离子会直接镀到锌上。所以每个半反应都有自己的隔室，叫做
**半电池 (half-cell)**：

| 反应中的离子化合物溶液 | 隔室 |
|---|---|
| 2 种不同的（这里：一种 $\ce{Zn^2+}$ 盐和一种 $\ce{Cu^2+}$ 盐） | 2 个半电池（2 个烧杯） |
| 只有 1 种 | 1 个隔室 |

再用三样连接把电路接通：

1. 一根**锌电极**放在 $\ce{Zn^2+}$ 溶液（如 $\ce{ZnSO4}$）中——阳极。
2. 一根**铜电极**放在 $\ce{Cu^2+}$ 溶液（如 $\ce{CuSO4}$ 或 $\ce{Cu(NO3)2}$）中——阴极。
3. 电极之间的**导线**供电子通过，溶液之间的**盐桥**供离子通过。

```apparatus
parts:
  - type: galvanic-cell
    left: "Zn（阳极）"
    right: "Cu（阴极）"
    left_liquid: clear
    left_particles: [{text: "Zn^{2+}", n: 3}, {text: "SO4^{2-}", n: 3, color: 2}]
    right_particles: [{text: "Cu^{2+}", n: 3}, {text: "SO4^{2-}", n: 3, color: 2}]
labels:
  - {text: 盐桥, to: galvanic-cell.bridge, side: right}
  - {text: "Zn → Zn^{2+} + 2e^{-}", to: galvanic-cell.left_liquid, side: bottom, offset: [50, 0]}
  - {text: "Cu^{2+} + 2e^{-} → Cu", to: galvanic-cell.right_liquid, side: bottom, offset: [-50, 0]}
caption: "Zn/Cu 原电池：电子沿导线从 Zn 流向 Cu"
```

### 活性电极 {#active-electrodes}

在 Zn/Cu 电池中，两个电极本身都参与反应：锌原子以离子形式离开阳极，铜离子在阴极上变成原子。

**活性电极 (active electrode)**
:   由参与电池氧化还原反应的金属制成的电极（如 Zn/Cu 电池中的 Zn 和 Cu），因此它会被消耗或有物质沉积在上面。

### 盐桥 {#the-salt-bridge}

没有盐桥，电池几乎马上就会停止工作。阳极烧杯里不断出现新的 $\ce{Zn^2+}$ 离子（**过量的 +**），阴极
烧杯里的 $\ce{Cu^2+}$ 离子不断减少（**过量的 −**）。积累的电荷会阻碍电子流动，直到电流停止。

**盐桥 (salt bridge)**
:   连接两个半电池的 U 形管，里面装满含有不参与反应的离子的凝胶；这些离子流入两个烧杯，抵消积累的电荷，使电池持续工作。

| 半电池 | 积累的电荷 | 从盐桥流入的离子 |
|---|---|---|
| 阳极（氧化） | $+$（新生成的 $\ce{Zn^2+}$） | 负离子（阴离子） |
| 阴极（还原） | $-$（$\ce{Cu^2+}$ 被消耗） | 正离子（阳离子） |

```apparatus
parts:
  - type: galvanic-cell
    electrons: none
    left_liquid: clear
    left_particles: [{text: "+", n: 5}, {text: "−", n: 2, color: 2}]
    right_particles: [{text: "−", n: 5, color: 2}, {text: "+", n: 2}]
labels:
  - {text: "含不参与反应\n离子的凝胶", to: galvanic-cell.bridge, side: right}
  - {text: "阴离子流入\n（抵消 +）", to: galvanic-cell.left_liquid, side: bottom, offset: [50, 0]}
  - {text: "阳离子流入\n（抵消 −）", to: galvanic-cell.right_liquid, side: bottom, offset: [-50, 0]}
caption: 盐桥使两个半电池都保持电中性
```

盐桥中的离子必须**不参与反应**（如 $\ce{K+}$ 和 $\ce{NO3^-}$），这样它们只平衡电荷，而不加入氧化还原反应。 {.star}

## 惰性电极 {#inert-electrodes}

有些氧化还原反应中没有可以当电极的固体金属——例如在酸中高锰酸根氧化碘离子：

$$\ce{2MnO4^- + 16H+ + 10I^-(aq) -> 2Mn^2+(aq) + 5I2(s) + 8H2O}$$

这里每种物质都是离子或非金属，所以电子需要别的东西来传导。**惰性电极 (inert electrode)**（石墨或铂）
可以做到：它传导电子，但从不参与反应。

**惰性电极 (inert electrode)**
:   能传导电子、但不参与反应的电极（石墨或铂）；在氧化还原反应不含任何金属时使用。

## 电池符号 {#cell-notation}

不必画出整套装置，电池可以写成一行：**阳极在左，阴极在右**。

!!! formula "电池符号"
    $$\underbrace{\ce{Zn(s)} \mid \ce{Zn^2+(aq)}}_{\text{阳极（氧化）}} \parallel \underbrace{\ce{Cu^2+(aq)} \mid \ce{Cu(s)}}_{\text{阴极（还原）}}$$

    "|" 单线 = 相界（如固体 $\ce{Fe(s)}$ 与 $\ce{Fe^2+(aq)}$ 接触）；"‖" 双线 = 盐桥（如 $\ce{Fe^2+} \parallel \ce{Ag+}$）。

**电池符号 (cell notation)**
:   把电池写成一行的方法，阳极在左、阴极在右，单线 "|" 表示相界，双线 "‖" 表示盐桥。

从左往右读，它沿着电子的路线：从 Zn 电极出来，穿过电池，进入 Cu 电极。使用惰性电极时，电极材料写在两端，
同一溶液中的物质用逗号隔开：

$$\text{石墨} \mid \ce{I^-} \mid \ce{I2} \parallel \ce{H+(aq)}, \ce{MnO4^-(aq)}, \ce{Mn^2+(aq)} \mid \text{石墨}$$
