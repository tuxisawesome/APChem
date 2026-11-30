---
title: 含氮碱与氨
unit: 2
description: 为什么含氮的碱（氨和胺）会用孤对电子夺取 H⁺——氨与胺的区别、氨的水解、胺 + 强酸，以及醋酸根离子 → 醋酸。
sources:
  - {nb: "1", pages: "20-22, 33"}
  - {nb: "class-notes", pages: "12-14"}
dates: ["9/8/26", "9/16/26"]
tags: [bases, ammonia, amines, lone pair, hydrolysis, Lewis structures, acetic acid]
source_hash: fb242e5e4131
---

## 含氮碱的化学 {#chemistry-of-n-containing-bases}

氨和胺之所以能作为碱，是因为氮的一个特点：它的**孤对电子 (lone pair)**。

<div class="cols sidebar" markdown>
<div markdown>
**氮**

- 氮位于 **5A 族**，所以有 5 个价电子。
- 其中三个电子未成对，另外两个组成一对**孤对电子**。

</div>
<div markdown>

```lewis
items:
  - molecule:
      atoms:
        N: {at: [0, 0], lone: [n], dots: [w, e, s]}
    label: "上方是孤对电子，\n3 个未成对 e⁻"
```

</div>
</div>

三个未成对电子形成三个键（与 H 或碳基团成键）。这些键**不参与反应**；参与**反应**的是孤对电子。

!!! teacher "Ms. Boppana"
    "Freaking lone pair!" The lone pair on nitrogen is what reacts, every time.

```lewis
items:
  - molecule:
      atoms:
        N: {at: [0, 0], lone: [n], circle: [n]}
        H1: {at: [-1, 0]}
        H2: {at: [1, 0]}
        H3: {at: [0, 1]}
      bonds: [[N, H1], [N, H2], [N, H3]]
    label: "氨，NH3"
  - {text: "vs"}
  - molecule:
      atoms:
        N: {at: [0, 0], lone: [n], circle: [n]}
        Q1: {el: "?", at: [-1, 0]}
        Q2: {el: "?", at: [1, 0]}
        Q3: {el: "?", at: [0, 1]}
      bonds: [[N, Q1], [N, Q2], [N, Q3]]
    label: "胺\n（? = H 或碳基团）"
caption: "圈出的孤对电子参与反应；与 H（或 ?）形成的键不参与反应。"
```

## 胺 {#amines}

**胺 (amines)** 是把氨中的 H 原子换成甲基 ($\ce{CH3}$) 得到的。氮仍然形成三个键，它的孤对电子保持不变。

这几个英文名称很容易混淆，所以数一数有几个 m：

<div class="mnemonic" markdown>

| 记忆关键 | 名称 | 是什么 |
|---|---|---|
| a**mm**onia / a**mm**ine | 氨 (ammonia，= ammine) | $\ce{NH3}$ 本身 |
| a**m**ine | 胺 (amine) | 一个或多个 H 被碳基团取代的 $\ce{NH3}$ |

</div>

氮上的每个"?"位置可以是 H，也可以是碳基团。常见的碳基团有：

| 基团 | 化学式 | 含一个该基团的胺 |
|---|---|---|
| **甲基 (methyl)** | $\ce{CH3}$ | 甲胺 (methylamine)，$\ce{CH3NH2}$ |
| **乙基 (ethyl)** | $\ce{C2H5}$ | 乙胺 (ethylamine)，$\ce{C2H5NH2}$ |
| **丙基 (propyl)** | $\ce{C3H7}$ | 丙胺 (propylamine)，$\ce{C3H7NH2}$ |

甲基胺类（含一个、两个或三个 $\ce{CH3}$ 基团）：

| 名称 | 化学式 | 由 $\ce{NH3}$ 如何得到 |
|---|---|---|
| **氨 (ammine，= ammonia)** | $\ce{NH3}$ | （起始分子） |
| **甲胺 (methylamine)** | $\ce{CH3NH2}$ | 把 1 个 H 换成 $\ce{CH3}$ |
| **二甲胺 (dimethylamine)** | $\ce{(CH3)2NH}$ | 把 2 个 H 换成 2 个 ($\ce{CH3}$) |
| **三甲胺 (trimethylamine)** | $\ce{(CH3)3N}$ | 把 3 个 H 换成 3 个 ($\ce{CH3}$) |

```lewis
items:
  - molecule:
      atoms:
        N: {at: [0, 0], lone: [n]}
        H1: {at: [-1, 0]}
        H2: {at: [1, 0]}
        H3: {at: [0, 1]}
      bonds: [[N, H1], [N, H2], [N, H3]]
    label: "氨 (ammine)\n（= ammonia）"
  - molecule:
      atoms:
        N: {at: [0, 0], lone: [n]}
        Me: {el: CH3, at: [-1.4, 0]}
        H1: {at: [1, 0]}
        H2: {at: [0, 1]}
      bonds: [[N, Me], [N, H1], [N, H2]]
    label: "甲胺"
  - molecule:
      atoms:
        N: {at: [0, 0], lone: [n]}
        Me1: {el: CH3, at: [-1.4, 0]}
        H1: {at: [1, 0]}
        Me2: {el: CH3, at: [0, 1]}
      bonds: [[N, Me1], [N, H1], [N, Me2]]
    label: "二甲胺"
  - molecule:
      atoms:
        N: {at: [0, 0], lone: [n]}
        Me1: {el: CH3, at: [-1.4, 0]}
        Me2: {el: CH3, at: [1.4, 0]}
        Me3: {el: CH3, at: [0, 1]}
      bonds: [[N, Me1], [N, Me2], [N, Me3]]
    label: "三甲胺"
caption: 每种胺都保留了氮的孤对电子。
```

在氨中，氮与 3 个氢成键，孤对电子保持不变。

## 氨 + 水（水解） {#ammonia-water-hydrolysis}

在**水解 (hydrolysis)** 反应中，物质与水 (HOH) 发生反应。

!!! question "氨在水解反应中与水反应。写出配平的净离子方程式。"
    把水写成 $\ce{H+}$ 和 $\ce{OH-}$：

    $$\ce{NH3} + \ce{H+}\,\ce{OH-}$$

### 为什么 H⁺ 会结合到孤对电子上 {#why-the-h-goes-to-the-lone-pair}

!!! formula "氢离子"
    $$\text{氢离子} = \ce{H+} = \text{一个质子}$$

- 氢离子总是想在 1s 轨道上拥有 2 个电子。
- 氮上的孤对电子正好适合 $\ce{H+}$。

```lewis
items:
  - id: nh3
    molecule:
      atoms:
        N: {at: [0, 0], lone: [n]}
        H1: {at: [-1, 0]}
        H2: {at: [1, 0]}
        H3: {at: [0, 1]}
      bonds: [[N, H1], [N, H2], [N, H3]]
  - op: "+"
  - id: hp
    molecule:
      atoms:
        H: {at: [0, 0], charge: "+"}
  - {text: "OH^-"}
  - op: "->"
  - molecule:
      bracket: true
      charge: "+"
      atoms:
        N: {at: [0, 0]}
        H1: {at: [-1, 0]}
        H2: {at: [1, 0]}
        H3: {at: [0, 1]}
        H4: {at: [0, -1]}
      bonds: [[N, H1], [N, H2], [N, H3], [N, H4]]
  - {text: "(OH)^-"}
arrows:
  - {from: nh3.N.lone.n, to: hp.H, bend: -45}
caption: H⁺ 结合到氮的孤对电子上，形成铵根离子。
```

### 方程式 {#the-equations}

!!! formula "氨的水解（分子方程式）"
    $$\ce{NH3 + HOH -> NH4OH}$$

    $\ce{NH4OH}$ 是**氢氧化铵 (ammonium hydroxide)**。它可溶（铵盐总是可溶的），所以在净离子方程式中写成离子 $\ce{NH4+}$ 和 $\ce{OH-}$。

!!! formula "氨的水解（净离子方程式）"
    $$\underbrace{\ce{NH3}}_{\text{分子}} + \underbrace{\ce{HOH}}_{\text{液体}} \rightarrow \ce{NH4+ + OH-}$$

在净离子方程式中，$\ce{NH3}$ 保持整体，因为它是分子化合物；HOH 也保持整体，因为它是液体。

如果生成 $\ce{OH-}$，就是碱性的。如果生成 $\ce{H+}$，就是酸性的。 {.star}

更多内容见[酸与碱](../04-acid-base/index.md)。

## 胺 + 强酸 {#amine-strong-acid}

胺与强酸的反应和氨与水的反应方式相同：$\ce{H+}$ 结合到氮的孤对电子上。强酸中可供夺取的 $\ce{H+}$ 要多得多。

!!! example "例题：甲胺 + 盐酸"
    $$\ce{CH3NH2 + HCl ->}$$

    | 反应物 | 是什么 | 在离子方程式中 |
    |---|---|---|
    | $\ce{CH3NH2}$（甲胺） | 弱碱，**不是离子化合物** | 保持整体 |
    | $\ce{HCl}$（盐酸） | **强酸**，可溶 | 拆成离子：$\ce{H+ + Cl-}$ |

    ```lewis
    items:
      - id: ma
        molecule:
          atoms:
            Me: {el: CH3, at: [-1.4, 0]}
            N: {at: [0, 0], lone: [n]}
            H1: {at: [1, 0]}
            H2: {at: [0, 1]}
          bonds: [[Me, N], [N, H1], [N, H2]]
        label: "甲胺"
      - op: "+"
      - id: hp
        molecule:
          atoms:
            H: {at: [0, 0], charge: "+"}
      - op: "+"
      - {text: "Cl^-"}
      - op: "->"
      - molecule:
          bracket: true
          charge: "+"
          atoms:
            Me: {el: CH3, at: [-1.4, 0]}
            N: {at: [0, 0]}
            H1: {at: [1, 0]}
            H2: {at: [0, 1]}
            H3: {at: [0, -1]}
          bonds: [[Me, N], [N, H1], [N, H2], [N, H3]]
        label: "甲基铵"
      - op: "+"
      - {text: "Cl^-", label: "旁观离子"}
    arrows:
      - {from: ma.N.lone.n, to: hp.H, bend: -45}
    caption: 来自 HCl 的 H⁺ 结合到氮上的孤对电子上。
    ```

    $\ce{Cl-}$ 是旁观离子，所以把它划掉：

    $$\ce{CH3NH2 + H+} + \cancel{\ce{Cl-}} \rightarrow \ce{(CH3NH3)+} + \cancel{\ce{Cl-}}$$

!!! formula "甲胺 + 强酸（净离子方程式）"
    $$\boxed{\ce{CH3NH2 + H+ -> (CH3NH3)+}}$$

    产物是**甲基铵 (methylammonium)** 离子。

所有含氮碱的反应都一样：碱 + $\ce{H+}$ 生成相应的"某铵 (-ammonium)"离子。

!!! formula "含氮碱 + H⁺ → 铵类离子"
    | 碱 | + $\ce{H+}$ → | 离子名称 |
    |---|---|---|
    | $\ce{NH3}$ | $\ce{(NH4)+}$ | 铵 (ammonium) |
    | $\ce{CH3NH2}$ | $\ce{(CH3NH3)+}$ | 甲基铵 (methylammonium) |
    | $\ce{(CH3)2NH}$ | $\ce{((CH3)2NH2)+}$ | 二甲基铵 (dimethylammonium) |
    | $\ce{(CH3)3N}$ | $\ce{((CH3)3NH)+}$ | 三甲基铵 (trimethylammonium) |

## 醋酸根离子与醋酸 {#acetate-ion-acetic-acid}

**醋酸根离子 (acetate ion)** $\ce{(CH3COO)-}$ 也会发生同样的事：来自 HOH 的 $\ce{H+}$ 结合到单键氧原子的一对孤对电子上，生成**醋酸 (acetic acid)**。

```lewis
items:
  - id: ac
    molecule:
      bracket: true
      charge: "-"
      atoms:
        Me: {el: CH3, at: [-1.4, 0]}
        C: {at: [0, 0]}
        O1: {at: [1, 0], lone: [n, e, s]}
        O2: {at: [0, 1], lone: [w, s]}
      bonds: [[Me, C], [C, O1], [C, O2, 2]]
    label: "醋酸根离子"
  - op: "+"
  - id: hp
    molecule:
      atoms:
        H: {at: [0, 0], charge: "+"}
  - {text: "(OH)^-"}
  - op: "->"
  - molecule:
      atoms:
        Me: {el: CH3, at: [-1.4, 0]}
        C: {at: [0, 0]}
        O1: {at: [1, 0], lone: [e, s]}
        H: {at: [1, -1]}
        O2: {at: [0, 1], lone: [w, s]}
      bonds: [[Me, C], [C, O1], [C, O2, 2], [O1, H]]
    label: "= 醋酸\n（因为有 H+）"
  - op: "+"
  - {text: "(OH)^-"}
arrows:
  - {from: ac.O1.lone.n, to: hp.H, bend: -45}
```

单键和双键会相互排斥。 {.star}

!!! formula "醋酸根离子 + HOH → 醋酸"
    $$\ce{(CH3COO)- + HOH -> CH3COOH + (OH)-}$$

只要有氢离子，它就想结合到孤对电子上。 {.star}
