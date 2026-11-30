---
title: 两性物质与多元酸
unit: 4
description: 既能表现为酸又能表现为碱的化合物（两性 (amphoteric) 与两性(质子) (amphiprotic) 的区别）、含氧酸中哪个 H 是酸性 H⁺、什么因素使含氧酸更强（O 原子更多、电负性更大、附近有 Cl 原子），以及一元酸 / 二元酸 / 三元酸（含 H₃PO₄ 的总 K）。
sources:
  - {nb: "1", pages: "59-61"}
  - {nb: "class-notes", pages: "52-55"}
dates: ["10/7/26", "10/8/26"]
tags: [amphoteric, amphiprotic, oxyacids, acid strength, electronegativity, polyprotic acids, sulfuric acid]
source_hash: ebdc9e5b9bd8
---

## 既是酸又是碱的化合物 {#compounds-that-are-both-an-acid-and-a-base}

如果一种化合物既能表现得像酸，又能表现得像碱，就称它为 **两性 (amphoteric)** 或
**两性(质子) (amphiprotic)** 物质。用哪个词取决于是否涉及 $\ce{H+}$：

<div class="tchart" markdown>
<div markdown>
**1. 两性 (Amphoteric)**

**不** 涉及 $\ce{H+}$。

例如，$\ce{Al(OH)3}$ 接受 $\ce{OH-}$ 的一对孤对电子，变成 $\ce{Al(OH)4-}$：

```lewis
rows:
  - - {id: al, text: "Al(OH)3"}
    - op: "+"
    - id: oh
      molecule:
        atoms:
          OH: {el: OH, at: [0, 0], lone: [w], circle: [w], charge: "-"}
  - - op: "->"
    - text: "Al(OH)4-"
arrows:
  - {from: oh.OH.lone.w, to: al, bend: 45}
```
</div>
<div markdown>
**2. 两性(质子) (Amphiprotic)**

**涉及** $\ce{H+}$。

例如，$\ce{HSO4-}$ 既可以接受也可以给出一个 $\ce{H+}$：

$$\underbrace{\ce{HSO4-}}_{\substack{\ce{H+}\ \text{受体}\\ \text{（碱）}}} \ce{-> H2SO4}$$

$$\underbrace{\ce{HSO4-}}_{\substack{\ce{H+}\ \text{给体}\\ \text{（酸）}}} \ce{-> SO4^2-}$$
</div>
</div>

## 含氧酸中哪个 H 是酸性 H⁺ 离子 {#which-h-in-an-oxyacid-is-the-acidic-h-ion}

含氧酸 (oxyacid) 中并不是每个 H 都会以 $\ce{H+}$ 的形式脱去。用乙酸 (acetic acid)（$\ce{CH3COOH}$）
可以看出是哪一个：

<div class="cols ruled" markdown>
<div markdown>
**乙酸 (Acetic Acid)**——$\ce{CH3COOH}$

```lewis
rows:
  - - molecule:
        atoms:
          C1: {at: [0, 0]}
          C2: {at: [1, 0]}
          H1: {at: [-1, 0]}
          H2: {at: [0, -1]}
          H3: {at: [0, 1]}
          O1: {at: [1, -1], lone: [w, e]}
          O2: {at: [2, 0], lone: [n, s]}
          H4: {at: [3, 0]}
        bonds: [[C1, H1], [C1, H2], [C1, H3], [C1, C2], [C2, O1, 2], [C2, O2], [O2, H4]]
  - - op: "<=>"
  - - molecule:
        atoms:
          C1: {at: [0, 0]}
          C2: {at: [1, 0]}
          H1: {at: [-1, 0]}
          H2: {at: [0, -1]}
          H3: {at: [0, 1]}
          O1: {at: [1, -1], lone: [w, e]}
          O2: {at: [2, 0], lone: [n, s, e], charge: "-"}
        bonds: [[C1, H1], [C1, H2], [C1, H3], [C1, C2], [C2, O1, 2], [C2, O2]]
    - op: "+"
    - text: "H+"
```
</div>
<div markdown>
含氧酸中 **连在氧原子上的氢** 才是“酸性”的 $\ce{H+}$ 离子。

!!! formula "乙酸的电离（酸性 H 在 O 上）"
    $$\ce{CH3COOH <=> CH3COO- + H+}$$
</div>
</div>

## 含氧酸的强弱 {#strength-of-oxyacids}

!!! objective "学生能够"
    根据分子中氧原子的数目判断含氧酸的强弱。

含氧酸的酸性 H 连在一个氧原子上（$\ce{H-O-X}$）。这个 $\ce{H+}$ 有多容易脱去，取决于分子其余部分
**把电子从 O–H 键上拉走** 的能力有多强：

- **被拉走的电子密度越多**，O–H 键就越弱。
- O–H 键越弱，$\ce{H+}$ 就越容易离开。
- $\therefore$ $K_a$ 越大 = **酸越强**。

在 $\ce{H2SO4}$ 中，电负性很大的 O 原子把电子从 S 和两个 H 原子上拉走，
所以两个 $\ce{H+}$ 都会脱去：

```lewis
items:
  - {id: hl, text: "H+"}
  - {op: "     "}
  - id: sa
    molecule:
      atoms:
        H1: {at: [-2, 0]}
        O1: {at: [-1, 0], lone: [n, s]}
        S: {at: [0, 0]}
        O2: {at: [1, 0], lone: [n, s]}
        H2: {at: [2, 0]}
        O3: {at: [0, -1], lone: [n, w, e]}
        O4: {at: [0, 1], lone: [s, w, e]}
      bonds: [[H1, O1, dative], [S, O1, dative], [S, O2, dative], [S, O3, dative], [S, O4, dative], [H2, O2, dative]]
    label: "H2SO4"
  - {op: "     "}
  - {id: hr, text: "H+"}
arrows:
  - {from: sa.H1, to: hl, bend: -50}
  - {from: sa.H2, to: hr, bend: 50}
caption: 键上的箭头指向吸引电子的原子；O 上的两个 H⁺ 都会脱去。
```

有三种因素会让含氧酸更强烈地吸引 O–H 键上的电子：**O 原子更多**、**中心原子电负性更大**，
以及 **附近有电负性大的原子**（如 Cl）。

### 氧原子越多 → 酸越强 {#more-oxygen-atoms-stronger-acid}

中心原子相同时，每多一个 O 原子，就会从 O–H 键上拉走更多电子密度，所以酸变得更强。

| 酸 | 名称 | O 原子数 | $K_a$ | 强弱 |
|---|---|:-:|---|---|
| $\ce{HClO}$ | 次氯酸 (hypochlorous acid) | 1 | $3.5\cdot10^{-8}$ | 弱 |
| $\ce{HClO2}$ | 亚氯酸 (chlorous acid) | 2 | $1.2\cdot10^{-2}$ | 弱 |
| $\ce{HClO3}$ | 氯酸 (chloric acid) | 3 | 非常大 | **强** |
| $\ce{HClO4}$ | 高氯酸 (perchloric acid) | 4 | 非常大 | **强**（最强） |

!!! formula "含氧酸强弱：O 原子数"
    $$\ce{HClO4} > \ce{HClO3} > \ce{HClO2} > \ce{HClO}$$
    中心原子相同：O 原子越多 → $K_a$ 越大 → 酸越强。

同样的规律也能解释强酸表：$\ce{H2SO4}$（4 个 O）是强酸，而 $\ce{H2SO3}$（3 个 O）是弱酸；
$\ce{HNO3}$（3 个 O）是强酸，而 $\ce{HNO2}$（2 个 O）是弱酸。

### 中心原子电负性越大 → 酸越强 {#more-electronegative-central-atom-stronger-acid}

当 O 原子数相同时（$\ce{H-O-X}$），比较 X 的 **电负性 (electronegativity, EN)**。电负性更大的 X
会把电子从 O 上拉走，O 再把电子从 H 上拉走：

```lewis
items:
  - id: hocl
    molecule:
      atoms:
        H: {at: [0, 0]}
        O: {at: [1, 0], lone: [n, s]}
        Cl: {at: [2, 0], lone: [n, s, e]}
      bonds: [[H, O, dative], [O, Cl, dative]]
    label: "HOCl"
  - op: "<=>"
  - {text: "H+"}
  - op: "+"
  - {text: "OCl-"}
caption: Cl 从 O 上拉走电子密度，O 再从 H 上拉走，所以 H⁺ 脱去。
```

| 酸 | X | X 的 EN | $K_a$ | |
|---|:-:|:-:|---|---|
| $\ce{HOCl}$ | Cl | 3.0 | $3.5\cdot10^{-8}$ | 最强 |
| $\ce{HOBr}$ | Br | 2.8 | $2.5\cdot10^{-9}$ | |
| $\ce{HOI}$ | I | 2.5 | $2.3\cdot10^{-11}$ | |
| $\ce{HOH}$ | H | 2.1 | 几乎不电离 | 最弱 |

沿表格往下，EN **逐渐减小**，所以 $K_a$ **逐渐减小**——酸越来越弱。

!!! formula "含氧酸强弱：X 的电负性（H–O–X）"
    $$K_a:\quad \ce{HOCl} > \ce{HOBr} > \ce{HOI} > \ce{HOH}$$
    X 的 EN 越大 → $K_a$ 越大 → 酸越强。

### 附近有电负性大的原子：氯代乙酸 {#electronegative-atoms-nearby-chloro-substituted-acetic-acids}

这种吸引作用也能沿着碳链传递。在 $\ce{-COOH}$ 基团中，C=O 的氧从 C 上拉电子，C 再从 O–H 的氧上
拉电子，这个氧又从 H 上拉电子。把 $\ce{CH3}$ 上的 H 原子换成电负性很大的 **Cl** 原子，
就会从 O–H 键上拉走更多电子密度：

```lewis
items:
  - id: a
    molecule:
      scale: 0.85
      atoms:
        C1: {at: [0, 0]}
        Ha: {el: H, at: [-1, 0]}
        Hb: {el: H, at: [0, -1]}
        Hc: {el: H, at: [0, 1]}
        C2: {at: [1, 0]}
        O1: {at: [1, -1], lone: [n, e]}
        O2: {at: [2, 0], lone: [n, s]}
        H: {at: [3, 0]}
      bonds: [[C1, Ha], [C1, Hb], [C1, Hc], [C1, C2], [C2, O1, 2], [O2, C2, dative], [H, O2, dative]]
    label: "a) CH3COOH"
  - op: "<"
  - id: b
    molecule:
      scale: 0.85
      atoms:
        C1: {at: [0, 0]}
        Ha: {el: H, at: [-1, 0]}
        Cl: {at: [0, -1], lone: [n, w, e]}
        Hc: {el: H, at: [0, 1]}
        C2: {at: [1, 0]}
        O1: {at: [1, -1], lone: [n, e]}
        O2: {at: [2, 0], lone: [n, s]}
        H: {at: [3, 0]}
      bonds: [[C1, Ha], [C1, Cl, dative], [C1, Hc], [C1, C2], [C2, O1, 2], [O2, C2, dative], [H, O2, dative]]
    label: "b) CH2ClCOOH"
  - op: "<"
  - id: c
    molecule:
      scale: 0.85
      atoms:
        C1: {at: [0, 0]}
        Ha: {el: H, at: [-1, 0]}
        Cl1: {el: Cl, at: [0, -1], lone: [n, w, e]}
        Cl2: {el: Cl, at: [0, 1], lone: [s, w, e]}
        C2: {at: [1, 0]}
        O1: {at: [1, -1], lone: [n, e]}
        O2: {at: [2, 0], lone: [n, s]}
        H: {at: [3, 0]}
      bonds: [[C1, Ha], [C1, Cl1, dative], [C1, Cl2, dative], [C1, C2], [C2, O1, 2], [O2, C2, dative], [H, O2, dative]]
    label: "c) CHCl2COOH"
caption: "酸性强弱 a < b < c：每多一个 Cl，就从 O–H 键上拉走更多电子密度。"
```

| | 酸 | Cl 原子数 | $K_a$ |
|---|---|:-:|---|
| a) | $\ce{CH3COOH}$（乙酸） | 0 | $1.8\cdot10^{-5}$ |
| b) | $\ce{CH2ClCOOH}$（氯乙酸） | 1 | $1.4\cdot10^{-3}$ |
| c) | $\ce{CHCl2COOH}$（二氯乙酸） | 2 | $5.1\cdot10^{-2}$ |
| | $\ce{CCl3COOH}$（三氯乙酸） | 3 | $2.2\cdot10^{-1}$ |

!!! formula "酸性强弱：氯代乙酸"
    $$\ce{CCl3COOH} > \ce{CHCl2COOH} > \ce{CH2ClCOOH} > \ce{CH3COOH}$$
    Cl 原子越多 → 从 O–H 上拉走的电子密度越多 → $K_a$ 越大 → 酸越强。

任何能把电子从 O–H 键上拉走的因素，都会让 $\ce{H+}$ 更容易脱去——酸更强。 {.star}

## 一元酸、二元酸和三元酸 {#monoprotic-diprotic-triprotic-acids}

酸按照能给出多少个质子（$\ce{H+}$）来命名，而且质子是一步一步给出的。

**一元酸 (monoprotic acid)**
:   一个质子，一步。

!!! formula "一元酸（一步）"
    $$\ce{HCl -> H+ + Cl-}$$

**二元酸 (diprotic acid)**
:   两个质子，两步。

!!! formula "二元酸的电离步骤（H₂SO₄）"
    1. $\ce{H2SO4 -> HSO4- + H+}$
    2. $\ce{HSO4- <=> SO4^2- + H+}$

在这两步中，$\ce{H2SO4}$ 是 **强酸**，而 $\ce{HSO4-}$ 是 **弱酸**。

**三元酸 (triprotic acid)**
:   三个质子，三步。磷酸 $\ce{H3PO4}$ 是典型例子。

!!! formula "三元酸的电离步骤（H₃PO₄）"
    1. $\ce{H3PO4 <=> H2PO4- + H+}$
    2. $\ce{H2PO4- <=> HPO4^2- + H+}$
    3. $\ce{HPO4^2- <=> PO4^3- + H+}$

$\ce{H3PO4}$ 是 **弱酸**，所以每一步都要用双箭头（$\rightleftharpoons$）。 {.star}

### 各步相加（盖斯定律的应用） {#adding-the-steps-hesss-law-application}

把三个电离步骤相加就得到总反应。就像化学平衡中的[反应相加](../03-equilibrium/manipulating-k.md)
一样，各步的 $K$ 值要 **相乘**。

| 步骤 | 反应 | $K$ |
|---|---|---|
| 1 | $\ce{H3PO4 <=> H2PO4- + H+}$ | $K_1$ |
| 2 | $\ce{H2PO4- <=> HPO4^2- + H+}$ | $K_2$ |
| 3 | $\ce{HPO4^2- <=> PO4^3- + H+}$ | $K_3$ |
| **总和** | $\ce{H3PO4 <=> PO4^3- + 3H+}$ | $K = K_1 K_2 K_3$ |

!!! formula "多元酸的总 K"
    $$K = K_1 \cdot K_2 \cdot K_3$$
    各步相加时，中间产物（$\ce{H2PO4-}$、$\ce{HPO4^2-}$）会抵消。
