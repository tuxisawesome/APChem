---
title: 电解
unit: 6
description: 电解池用电源迫使非自发的氧化还原反应发生——电解水（E°cell = −1.23 V）、熔融 NaCl 与稀、浓 NaCl 溶液的比较、为什么生成 Cl₂ 而不是 O₂，以及电解 CuCl₂ 和 CuSO₄ 溶液。
sources:
  - {nb: "1", pages: "107-108, 110-113"}
  - {nb: "class-notes", pages: "118-135"}
dates: ["12/9/26", "12/10/26"]
tags: [electrochemistry, electrolysis, electrolytic cell, inert electrode, cell potential, non-spontaneous]
source_hash: d401349d3c92
---

## 电解池 {#electrolytic-cells}

原电池靠自身"顺坡而下"。**电解池 (electrolytic cell)** 则把反应"推上坡"：反应的 $E^{\circ}_{cell} < 0$，
不会自己发生，必须由**电源 (power supply)** (PS) 推动电子通过它。

**电解 (electrolysis)**
:   用电源提供的电流迫使非自发的氧化还原反应（$E^{\circ}_{cell} < 0$）在电解池中发生。

和[原电池](galvanic-cells.md)相比，哪些不变、哪些改变：

| | 原电池 | 电解池 |
|---|---|---|
| 氧化发生在… | 阳极 | 阳极 |
| 还原发生在… | 阴极 | 阴极 |
| $E^{\circ}_{cell}$ | $> 0$ | $< 0$ |
| 推动电子的是 | 反应本身 | 电源 |

电源必须提供**至少** $\left|E^{\circ}_{cell}\right|$ 伏特，否则什么都不会发生。 {.star}

!!! example "例题：让 Zn/Cu 电池反向进行"
    把 [Zn/Cu 原电池](galvanic-cells.md#the-zncu-cell)反过来：

    $$\ce{Cu(s) + Zn^2+(aq) -> Cu^2+(aq) + Zn(s)}$$

    现在 Cu 被氧化（阳极），$\ce{Zn^2+}$ 被还原（阴极）：

    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = -0.76\ V - (0.34\ V) = -1.10\ V$$

    ∴ 非自发：电源至少要推动 $+1.10\ V$——正好等于正向电池产生的电压。

```apparatus
parts:
  - type: galvanic-cell
    power: true
    left: "Cu 阳极"
    right: "Zn 阴极"
    left_particles: [{text: "Cu^{2+}", n: 3}, {text: "SO4^{2-}", n: 3, color: 2}]
    right_liquid: clear
    right_particles: [{text: "Zn^{2+}", n: 3}, {text: "SO4^{2-}", n: 3, color: 2}]
labels:
  - {text: "电源：至少\n+1.10 V", to: galvanic-cell.power, side: right}
caption: 同样的两个半电池，但电源把电子推向相反的方向
```

## 电解水 {#electrolysis-of-water}

水不会自己分解成 $\ce{H2}$ 和 $\ce{O2}$，但用电源和两根惰性铂电极可以迫使它分解：

$$\ce{2H2O(l) -> 2H2(g) + O2(g)}$$

水中含有少量 $\ce{H+}$ 和 $\ce{OH^-}$ 离子（$\ce{HOH <=> H+ + OH^-}$）。两个电极各处理其中一种：

- 在**阴极**，水/氢被还原成 $\ce{H2}$ 气体。
- 在**阳极**，氢氧根被氧化成 $\ce{O2}$ 气体。

!!! formula memorize "电解水：半电池反应"
    **阴极（还原）**

    $$\ce{4H2O + 4e- -> 2H2(g) + 4OH^-} \qquad E^{\circ}_{cathode} = -0.83\ V$$

    **阳极（氧化）**

    $$\ce{4OH^- -> O2(g) + 2H2O + 4e-} \qquad E^{\circ}_{anode} = +0.40\ V$$

    两个半反应都按 **4 mol e⁻** 书写，即每生成一个 $\ce{O2}$ 转移的电子数。

!!! formula memorize "电解水：电池电势"
    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = -0.83\ V - 0.40\ V = -1.23\ V$$

    为负，所以反应非自发：电源必须提供至少 $1.23\ V$。

```apparatus
parts:
  - type: electrolytic-cell
    left: "阳极：O2"
    right: "阴极：H2"
    particles: [{text: "H2O", n: 3}, {text: "H^{+}", n: 2, color: 2}, {text: "OH^{-}", n: 2, color: 3}]
labels:
  - {text: "电源：至少\n1.23 V", to: electrolytic-cell.power, side: right}
  - {text: "HOH ⇌ H^{+} + OH^{-}", to: electrolytic-cell.liquid, side: right}
caption: 用惰性 Pt 电极电解水
```

数电子就能预测气体体积：4 e⁻ 生成 $\ce{2H2}$，却只生成 $\ce{1O2}$，所以阴极产生的气体是阳极的**两倍**。 {.star}

### 为什么要加电解质 {#why-add-an-electrolyte}

纯水几乎不导电——离子太少，电解进行得极慢。离子还会堆积在电极附近（阳极附近是 $\ce{H+}$，阴极附近是
$\ce{OH^-}$），阻碍更多电流通过。溶入**电解质 (electrolyte)** 能同时解决这两个问题：它的离子传导电流，
并抵消堆积的电荷。

问题在于：电解质自己的离子必须在两个电极上都*竞争不过*水，否则反应的就是它们。

| 电极 | 来自电解质的竞争者 | 为什么还是水赢 | 好的选择 |
|---|---|---|---|
| 阴极 | 阳离子 | 第 1、2 族阳离子比水难还原得多（如 $\ce{Na+}$：$-2.71\ V$） | $\ce{Li+}$、$\ce{Na+}$、$\ce{K+}$、$\ce{Rb+}$、$\ce{Cs+}$、$\ce{Mg^2+}$、$\ce{Ca^2+}$、$\ce{Sr^2+}$、$\ce{Ba^2+}$ |
| 阳极 | 阴离子 | 硫酸根极难被氧化 | $\ce{SO4^2-}$（$\ce{H2SO4}$、$\ce{Na2SO4}$），或 $\ce{OH^-}$ 本身（$\ce{KOH}$、$\ce{NaOH}$） |

阳极半反应也可以在酸性条件下配平：$\ce{2H2O -> O2(g) + 4H+ + 4e-}$（还原的 $E^{\circ} = +1.23\ V$）。
只有用同样方式配平的两个半反应才能相加——都用酸，或都用碱。

## 电解 NaCl {#electrolysis-of-nacl}

电解 NaCl 的产物取决于**周围有多少水**，因为水会和两种离子竞争。使用惰性石墨或铂电极。

| | 熔融 NaCl | 稀 NaCl(aq) | 浓 NaCl(aq)（盐水） |
|---|---|---|---|
| 存在的粒子 | 只有 $\ce{Na+}$ 和 $\ce{Cl^-}$（没有水） | 大部分是水，少量 NaCl | 大量 $\ce{Na+}$ 和 $\ce{Cl^-}$，水较少 |
| 阴极（还原） | $\ce{Na+ + e- -> Na(l)}$——没有别的可还原 | 水：$\ce{2H2O + 2e- -> H2 + 2OH^-}$ | 还是水；$\ce{Na+}$ 是旁观离子 |
| 阳极（氧化） | $\ce{2Cl^- -> Cl2(g) + 2e-}$ | 水/$\ce{OH^-}$ → 主要是 $\ce{O2}$ | $\ce{2Cl^- -> Cl2(g) + 2e-}$——大量的 $\ce{Cl^-}$ 获胜 |
| 产物 | Na 金属 + $\ce{Cl2}$ | $\ce{H2}$ + $\ce{O2}$（基本上就是电解水） | $\ce{H2}$ + $\ce{Cl2}$ + NaOH |

在水中，$\ce{Na+}$ **永远不会**被还原：水（$-0.83\ V$）比 $\ce{Na+}$（$-2.71\ V$）容易还原得多。即使生成了
Na，它也会和水反应，照样生成 $\ce{H2}$。 {.star}

```apparatus
parts:
  - type: electrolytic-cell
    left: "阳极：Cl2"
    right: "阴极：H2"
    particles: [{text: "Na^{+}", n: 3}, {text: "Cl^{-}", n: 4, color: 2}, {text: "H2O", n: 2, color: 3}]
labels:
  - {text: "2Cl^{-} → Cl2 + 2e^{-}", to: electrolytic-cell.left_electrode, side: left}
  - {text: "2H2O + 2e^{-} → H2 + 2OH^{-}", to: electrolytic-cell.right_electrode, side: right}
caption: "电解盐水：Na⁺ 和 OH⁻ 留下来成为 NaOH"
```

!!! formula "电解盐水（浓 NaCl）"
    $$\ce{2NaCl(aq) + 2H2O(l) -> H2(g) + Cl2(g) + 2NaOH(aq)}$$

    净离子方程式（$\ce{Na+}$ 是旁观离子）：$\ce{2H2O(l) + 2Cl^-(aq) -> 2OH^-(aq) + H2(g) + Cl2(g)}$

电解盐水是重要的工业过程（"氯碱工业"），因为三种产物都有用。可以观察到的几点：

- 随着 $\ce{OH^-}$ 生成，溶液变成**碱性**：通用指示剂由绿色（约 pH 7）变为蓝紫色。
- 按电子数预测 $\ce{H2 : Cl2}$ 的体积比为 1 : 1（各 2 e⁻），但收集到的 $\ce{Cl2}$ 稍少：它微溶于水，并且会与
  NaOH 反应（生成漂白剂 NaOCl）。

| 气体 | 生成于 | 检验 |
|---|---|---|
| 氢气 | 阴极 (−) | 无色；点燃的木条发出"噗"的爆鸣声 |
| 氯气 | 阳极 (+) | 浅绿色；使湿润的蓝色石蕊试纸变红，然后漂白成白色 |

### 为什么阳极生成的 Cl₂ 比 O₂ 多 {#why-cl2-not-o2}

按照电势表，应该先氧化 $\ce{OH^-}$——它比 $\ce{Cl^-}$ 更容易失去电子：

| 阳极上的氧化 | 氧化电势 | 标准条件下 |
|---|:-:|---|
| $\ce{4OH^- -> O2 + 2H2O + 4e-}$ | $-0.40\ V$ | 更容易 ✓ |
| $\ce{2Cl^- -> Cl2 + 2e-}$ | $-1.36\ V$ | 更难 |

但盐水**不是**标准条件。$[\ce{Cl^-}]$ 非常大，而 $[\ce{OH^-}]$ 非常小。根据勒夏特列原理 (Le Chatelier's principle)，
大量的 $\ce{Cl^-}$ 使 $\ce{Cl2 + 2e- <=> 2Cl^-}$ 向左移动，让 $\ce{Cl2}$ 的还原电势不那么正
（[能斯特方程](free-energy-cell-potential.md#nernst-equation)正好说明了这一点）。$\ce{Cl^-}$ 离子变得更愿意
失去电子，而且它们在电极表面的数量也远远多于 $\ce{OH^-}$。

∴ 在浓 NaCl 中，$\ce{Cl2}$ 是阳极的主要气体，只有微量 $\ce{O2}$。

随着电解进行，平衡又会移回来：$\ce{Cl^-}$ 被消耗，而 $\ce{OH^-}$ 不断积累，所以生成的 $\ce{O2}$ 越来越多。
在很稀的 NaCl 中，一开始就是 $\ce{O2}$ 占优。 {.star}

## 单池电解 {#single-cell-electrolysis}

溶液中只有**一种**离子化合物时，就只有一种溶液，所以两个电极放在同一个隔室里——不需要盐桥。

| 溶液中的离子化合物 | 隔室 |
|---|---|
| 两种不同的 | 2 个（用盐桥连接） |
| 一种 | 1 个 |

在每个电极上，列出**所有**可能反应的粒子（包括水），然后选出赢家：

- **阴极：**还原电势**最高**的粒子被还原。
- **阳极：**最容易被氧化的粒子被氧化——除非浓度改变了胜负，就像上面的 $\ce{Cl^-}$。

### 电解 CuCl₂ 溶液 {#electrolysis-of-cucl2}

$\ce{CuCl2(aq)}$ 中含有 $\ce{Cu^2+}$、$\ce{Cl^-}$ 和水。各电极上的竞争者：

| 电极 | 候选半反应（$E^{\circ}$ 按还原计） | 赢家 |
|---|---|---|
| 阴极 | $\ce{Cu^2+ + 2e- -> Cu(s)}$（$+0.34\ V$）对 $\ce{2H2O + 2e- -> H2 + 2OH^-}$（$-0.83\ V$） | $\ce{Cu^2+}$：电势高得多，所以析出铜（只有少量 $\ce{H2}$） |
| 阳极 | $\ce{2Cl^- -> Cl2 + 2e-}$（$+1.36\ V$）对 $\ce{4OH^- -> O2 + 2H2O + 4e-}$（$+0.40\ V$） | $\ce{Cl^-}$：$\ce{Cl^-}$ 远多于 $\ce{OH^-}$（见[上文](#why-cl2-not-o2)），所以主要是 $\ce{Cl2}$，有微量 $\ce{O2}$ |

```apparatus
parts:
  - type: electrolytic-cell
    left: "阳极"
    right: "阴极"
    liquid: blue
    particles: [{text: "Cu^{2+}", n: 3}, {text: "Cl^{-}", n: 4, color: 2}, {text: "H2O", n: 2, color: 3}]
labels:
  - {text: "2Cl^{-} → Cl2 + 2e^{-}", to: electrolytic-cell.left_electrode, side: left}
  - {text: "Cu^{2+} + 2e^{-} → Cu(s)", to: electrolytic-cell.right_electrode, side: right}
caption: "电解 CuCl₂(aq)：阴极析出铜，阳极生成氯气"
```

!!! example "例题：电解 CuCl₂ 的 E°cell"
    阴极：$\ce{Cu^2+ + 2e- -> Cu}$，$E^{\circ}_{cathode} = 0.34\ V$。
    阳极：$\ce{2Cl^- -> Cl2 + 2e-}$，$E^{\circ}_{anode} = 1.36\ V$（按还原计）。

    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = 0.34\ V - 1.36\ V = -1.02\ V$$

    ∴ 非自发：电源必须提供至少 $1.02\ V$。

### 电解 CuSO₄ 溶液 {#electrolysis-of-cuso4}

$\ce{CuSO4(aq)}$ 在阴极上的表现和 $\ce{CuCl2}$ 一样，但硫酸根不能被氧化，所以阳极上发生什么取决于阳极的材料。

| 电极 | 阴极 | 阳极 | $\ce{Cu^2+}$ 的蓝色 |
|---|---|---|---|
| 惰性（石墨或 Pt） | $\ce{Cu^2+ + 2e- -> Cu(s)}$：析出铜 | 水被氧化：$\ce{2H2O -> O2(g) + 4H+ + 4e-}$ | 随着 $\ce{Cu^2+}$ 被消耗而变浅 |
| 铜 | $\ce{Cu^2+ + 2e- -> Cu(s)}$：析出铜 | 阳极本身溶解：$\ce{Cu(s) -> Cu^2+ + 2e-}$ | 保持不变 |

- 用**惰性**阳极时，能被氧化的只有水和少量 $\ce{OH^-}$ 离子，所以看到 $\ce{O2}$ 气泡，溶液慢慢变酸。
- 用**铜**阳极时，铜金属比水更容易被氧化，所以溶解的是阳极。阳极每生成一个 $\ce{Cu^2+}$，就补上阴极析出的
  一个（各 2 e⁻），所以阳极减少的质量等于阴极增加的质量。铜的精炼和镀铜就是这样做的（[电镀](electroplating.md)）。

!!! teacher "Ms. Boppana"
    "You ASSALT me by not knowing salt."
