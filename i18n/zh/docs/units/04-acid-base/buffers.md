---
title: 盐与缓冲溶液
unit: 4
description: 什么是盐，盐溶液是酸性、碱性还是中性，什么是缓冲溶液以及它如何抵抗外加的酸或碱，亨德森–哈塞尔巴尔赫方程，以及缓冲溶液 pH 计算题（两种解法）。
sources:
  - {nb: "1", pages: "71-77"}
  - {nb: "class-notes", pages: "56-57, 59-74, 76-88, 94-96"}
dates: ["10/15/26", "10/19/26"]
tags: [buffers, salts, salt hydrolysis, Henderson-Hasselbalch, common ion, pKa, RICE]
source_hash: df36bcab0631
---

!!! objective "学生能够"
    - 定义缓冲溶液，并计算由反应得到的缓冲溶液的 pH。
    - 判断酸碱反应生成的盐溶液是酸性、碱性还是中性。

!!! objective "语言目标"
    - 缓冲溶液 (buffer)
    - pH、pOH
    - 写出方程式
    - 强酸/强碱与弱酸/弱碱，以及电离/反应

## 什么是盐？ {#what-is-a-salt}

酸和碱反应时，**阳离子来自碱**，**阴离子来自酸**。两者结合在一起就是盐 (salt)。

```lewis
items:
  - {id: hcl, text: "HCl", label: SA}
  - op: "+"
  - {id: naoh, text: "NaOH", label: SB}
  - op: "->"
  - {id: nacl, text: "NaCl"}
  - op: "+"
  - {text: "H2O"}
arrows:
  - {from: naoh.top, to: nacl.top, label: "阳离子来自碱", bend: -34}
  - {from: hcl.bottom, to: nacl.bottom, label: "阴离子来自酸", bend: 44}
caption: 盐的阳离子来自碱，阴离子来自酸
```

!!! formula "盐"
    $$\text{来自碱的阳离子} + \text{来自酸的阴离子} \;\Longrightarrow\; \text{盐}$$

$\ce{NH3}$ 有一对孤对电子，所以它能接受一个 $\ce{H+}$，起碱的作用。 {.star}

!!! teacher "Ms. Boppana"
    "The FREAKING lone pair!" — about $\ce{NH3}$

## 盐溶液是酸性、碱性还是中性？ {#is-the-salt-solution-acidic-basic-or-neutral}

酸和碱反应后，盐留在水中溶解着。盐的每种离子都可能与水 (HOH) 反应——这叫**水解 (hydrolysis)**——正是它决定了盐溶液的 pH。

只有来自**弱**酸或弱碱的离子才会与 HOH 反应。来自**强**酸或强碱的离子不反应——它即使生成 SA 或 SB，也会马上再次 100% 电离，所以把它划掉。 {.star}

如果参与反应的离子生成 $\ce{OH-}$，溶液呈碱性；如果生成 $\ce{H+}$，溶液呈酸性。

| 反应 | 例子 | 盐 | 与 HOH 反应的离子 | 生成 | 盐溶液 |
|---|---|---|---|---|---|
| **SA + SB** | $\ce{HCl + NaOH}$ | $\ce{NaCl}$ | 无 | — | **中性**，pH = 7 |
| **WA + SB** | $\ce{HF + NaOH}$ | $\ce{NaF}$ | $\ce{F-}$（来自 WA） | $\ce{OH-}$ | **碱性**，pH > 7 |
| **SA + WB** | $\ce{HCl + NH3}$ | $\ce{NH4Cl}$ | $\ce{NH4+}$（来自 WB） | $\ce{H+}$ | **酸性**，pH < 7 |
| **WA + WB** | $\ce{HF + NH3}$ | $\ce{NH4F}$ | 两者都反应 | $\ce{H+}$ 和 $\ce{OH-}$ | 比较 $K_a$ 与 $K_b$ |

```phscale
markers:
  - {pH: 4.5, label: "NH4Cl (SA + WB)"}
  - {pH: 9.5, label: "NaF (WA + SB)"}
caption: NaCl (SA + SB) 正好在 7；NH₄Cl 呈酸性，NaF 呈碱性。重要的是在 7 的哪一侧，而不是具体数值。
```

!!! formula "盐的水解（离子 + HOH）"
    $$\text{来自 WA 的阴离子：}\quad \ce{A- + HOH <=> HA + OH-} \quad (\text{碱性})$$
    $$\text{来自 WB 的阳离子：}\quad \ce{NH4+ + HOH <=> NH4OH + H+} \quad (\text{酸性})$$

### 四种情况 {#the-four-cases}

每种情况都按同样的方式写：先写酸碱反应，再写盐的每种离子与 HOH 的反应。

!!! example "例题：SA + SB — HCl + NaOH"
    $$\overset{\text{SA}}{\ce{HCl}} + \overset{\text{SB}}{\ce{NaOH}} \ce{->[stoic step]} \ce{H2O + NaCl}$$

    $$\ce{Na+ + HOH ->} \cancel{\ce{NaOH + H+}} \qquad \ce{Cl- + HOH ->} \cancel{\ce{HCl + OH-}}$$

    $\ce{NaOH}$ 是 SB，$\ce{HCl}$ 是 SA，所以两种离子都不与水反应。只剩下 $\ce{HOH + Na+ + Cl-}$。

    $\therefore$ **中性**，pH = 7。

!!! example "例题：WA + SB — HF + NaOH"
    $$\overset{\text{WA}}{\ce{HF}} + \overset{\text{SB}}{\ce{NaOH}} \ce{->[stoic step]} \ce{NaF + HOH}$$

    ```lewis
    rows:
      - - {text: "HF", label: WA}
        - op: "+"
        - {text: "NaOH", label: SB}
        - op: "->"
        - {id: na, text: "Na+"}
        - {id: f, text: "F-"}
        - op: "+"
        - {text: "HOH"}
      - - {id: naoh2, text: "NaOH", label: "✗ SB"}
        - {text: "      "}
        - {id: prod, text: "HF + OH-", label: "✓ 碱性"}
    arrows:
      - {from: na.bottom, to: naoh2.top, label: HOH, bend: 30}
      - {from: f.bottom, to: prod.top, label: HOH, bend: -30}
    caption: 只有来自弱酸的离子 (F⁻) 与水反应
    ```

    $$\ce{Na+ + HOH ->} \cancel{\ce{NaOH + H+}} \qquad \ce{F- + HOH <=>} \overset{\text{WA}}{\ce{HF}} + \ce{OH-}\;\checkmark$$

    $[\ce{OH-}]$ 增大，使 pH > 7。$\therefore$ **碱性。**

    任何 SB 都一样——例如 $\ce{LiOH + HF -> LiF + HOH}$：$\ce{Li+}$ 不起作用，$\ce{F-}$ 生成 $\ce{OH-}$，所以 $\ce{LiF}$ 溶液呈碱性。

!!! example "例题：SA + WB — HCl + NH₃"
    $$\overset{\text{SA}}{\ce{HCl}} + \overset{\text{WB}}{\ce{NH3}} \ce{->[stoic step]} \ce{NH4+ Cl-}$$

    $$\ce{NH4+ + HOH <=>} \overset{\text{WB}}{\ce{NH4OH}} + \ce{H+}\;\checkmark \qquad \ce{Cl- + HOH ->} \cancel{\ce{HCl + OH-}}$$

    $\ce{NH4OH}$ 其实就是溶在水中的 $\ce{NH3}$（$\ce{NH3 + HOH}$），是弱碱，所以这个反应确实会发生。$\ce{HCl}$ 是 SA，所以 $\ce{Cl-}$ 不起作用。

    $\ce{H+}$ 使 pH < 7。$\therefore$ 盐溶液呈**酸性。**

!!! example "例题：WA + WB — HF + NH₃"
    两者都是弱的，所以连酸碱反应本身也要用双箭头：

    $$\overset{\text{WA}}{\ce{HF}} + \overset{\text{WB}}{\ce{NH3}} \ce{<=>} \ce{NH4F}$$

    两种离子都来自弱的一方，所以**两种**都与 HOH 反应：

    $$\ce{NH4+ + HOH <=> NH4OH + H+}\;\checkmark \qquad \ce{F- + HOH <=> HF + OH-}\;\checkmark$$

    哪种离子反应得更多，哪种就占上风。比较阳离子的 $K_a$ 和阴离子的 $K_b$（用 $K_b(\ce{NH3}) = 1.8\cdot10^{-5}$ 和 $K_a(\ce{HF}) = 7.2\cdot10^{-4}$）：

    $$K_a(\ce{NH4+}) = \frac{1\cdot10^{-14}}{1.8\cdot10^{-5}} = 5.56\cdot10^{-10} \qquad K_b(\ce{F-}) = \frac{1\cdot10^{-14}}{7.2\cdot10^{-4}} = 1.39\cdot10^{-11}$$

    | 比较 | 盐溶液 |
    |---|---|
    | $K_a$（阳离子）$>$ $K_b$（阴离子） | 酸性 |
    | $K_a$（阳离子）$<$ $K_b$（阴离子） | 碱性 |
    | $K_a$（阳离子）$=$ $K_b$（阴离子） | 中性 |

    $\therefore$ $5.56\cdot10^{-10} > 1.39\cdot10^{-11}$，所以 $\ce{NH4F}$ 溶液呈**弱酸性。**

同样的道理也决定了滴定等当点处的 pH——见[酸碱滴定](titrations.md)。

## 缓冲溶液 {#buffers}

**缓冲溶液 (buffer solution)** 是加入少量**强**酸或强碱后 pH 基本不变的溶液。它能**使溶液的 pH 保持恒定**。

例如，**血液就是一种缓冲溶液**——它的 pH 稳定在约 7.4（主要的缓冲对是 $\ce{H2CO3}$ / $\ce{HCO3-}$）。

### 缓冲溶液的组成 {#how-a-buffer-is-made}

缓冲溶液总是由一种弱酸及其共轭碱（或一种弱碱及其共轭酸）组成，两者具有**同离子 (common ion)**。

这两种化合物**必须**有同离子——没有同离子，就不是缓冲溶液。 {.star}

1. **弱酸 + 共轭弱碱**（弱酸的盐）。例如 $\ce{HF}$ + $\ce{NaF}$：

    ```lewis
    items:
      - {id: hf, text: "HF", label: WA}
      - op: "+"
      - {id: naf, text: "NaF", label: "WA 的盐"}
    braces:
      - {from: hf, to: naf, text: "同离子：F-"}
    ```

2. **弱碱 + 共轭弱酸**（弱碱的盐）。例如 $\ce{NH3}$ 和 $\ce{NH4+}$，由 $\ce{NH3 + HF -> NH4F}$ 得到（$\ce{NH4F}$ = $\ce{NH4+ + F-}$）。
   $\ce{NH4+}$ 就是孤对电子上接了一个 $\ce{H+}$ 的 $\ce{NH3}$，所以两者共有 $\ce{NH3}$。
   $\ce{NH4+}$ 通常来自铵盐，例如 $\ce{NH4Cl}$ 或 $\ce{NH4I}$。

更多缓冲对：

| 缓冲溶液 | 弱的部分 | 盐（共轭） | 同离子 |
|---|---|---|---|
| $\ce{HF + NaF}$ | WA $\ce{HF}$ | $\ce{NaF}$ | $\ce{F-}$ |
| $\ce{H2CO3 + NaHCO3}$ | WA $\ce{H2CO3}$ | $\ce{NaHCO3}$ | $\ce{HCO3-}$ |
| $\ce{CH3COOH + CH3COONa}$ | WA $\ce{CH3COOH}$ | $\ce{CH3COONa}$ | $\ce{CH3COO-}$ |
| $\ce{NH3 + NH4Cl}$ | WB $\ce{NH3}$ | $\ce{NH4Cl}$ | $\ce{NH4+}$ |

缓冲溶液的两个部分**彼此不反应**：$\ce{HF + NaF}\ \nrightarrow$（不反应）。所以如果缓冲溶液只是混合而成，就**没有化学计量步骤**——浓度直接代入亨德森–哈塞尔巴尔赫方程（或 RICE 表）。

缓冲溶液也可以**通过反应得到**：弱酸加上较少量的强碱。SB 消耗掉一部分 WA，把它变成共轭碱，于是剩下的是 WA + 它的共轭碱——即缓冲溶液（见[例题：由反应得到的缓冲溶液](#example-buffer-from-a-reaction)）。

### 缓冲溶液如何抵抗外加的酸或碱 {#how-a-buffer-resists-added-acid-or-base}

缓冲溶液之所以能保持 pH，是因为它对每一种"入侵者"都准备好了能与之反应的成分。这两个反应都是化学计量步骤——强酸或强碱与弱的一方完全反应。

!!! formula "缓冲溶液对抗外加强酸/强碱"
    $$\text{外加 SB：}\quad \overset{\text{WA}}{\ce{HA}} + \overset{\text{SB}}{\ce{OH-}} \ce{->[stoic step]} \ce{A- + HOH}$$
    $$\text{外加 SA：}\quad \overset{\text{WB}}{\ce{A-}} + \overset{\text{SA}}{\ce{H+}} \ce{->[stoic step]} \ce{HA}$$

- **外加的强碱**被**弱酸**消耗：HA 少一点，A⁻ 多一点。
- **外加的强酸**被**共轭碱**消耗：A⁻ 少一点，HA 多一点。
- 强酸或强碱被换成了弱的一方，比值 $\frac{[\text{B}]}{[\text{A}]}$ 只变化一点点——所以 pH 几乎不动。（例题见[向缓冲溶液中加入强碱](#adding-a-strong-base-to-a-buffer)。）

### 亨德森–哈塞尔巴尔赫方程 {#hendersonhasselbalch-equation}

**亨德森–哈塞尔巴尔赫方程 (Henderson–Hasselbalch equation)** 用来求缓冲溶液的 pH。它由弱酸的 $K_a$ 表达式推出：

$$\text{弱酸：}\quad \ce{HA <=>[EQ step] H+ + A-} \qquad K_a = \frac{[\ce{H+}]_{eq}[\ce{A-}]_{eq}}{[\ce{HA}]_{eq}}$$

解出 $[\ce{H+}]$：

$$[\ce{H+}] = \frac{K_a[\ce{HA}]}{[\ce{A-}]}$$

两边取 $-\log$（乘积的对数等于对数之和）：

$$\underbrace{-\log[\ce{H+}]}_{\text{pH}} = \underbrace{-\log K_a}_{\text{p}K_a} - \log\left(\frac{[\ce{HA}]}{[\ce{A-}]}\right)$$

$$\text{pH} = \text{p}K_a - \log\left(\frac{[\ce{HA}]}{[\ce{A-}]}\right)$$

把分数倒过来，对数的符号也随之改变，于是得到需要背下来的形式：

!!! formula memorize "亨德森–哈塞尔巴尔赫方程"
    $$\text{pH} = \text{p}K_a + \log\left(\frac{[\ce{A-}]}{[\ce{HA}]}\right) = \text{p}K_a + \log\left(\frac{[\text{Base}]}{[\text{Acid}]}\right)$$
    Base = 共轭碱，Acid = 弱酸——两者具有**同离子**。

!!! formula "酸和碱相等的缓冲溶液"
    如果比值 $\dfrac{[\text{B}]}{[\text{A}]} = 1$，那么 $\log\left(\dfrac{[\text{B}]}{[\text{A}]}\right) = \log(1) = 0$，所以 $\text{pH} = \text{p}K_a$。

对于**弱碱缓冲溶液**（如 $\ce{NH3 + NH4Cl}$），用同一个方程：Base = $\ce{NH3}$，Acid = $\ce{NH4+}$，$\text{p}K_a$ 是共轭酸 $\ce{NH4+}$ 的 $\text{p}K_a$。如果题目给的是 $K_b$，先用 $K_a\cdot K_b = 1\cdot10^{-14}$（或 $\text{p}K_a = 14 - \text{p}K_b$）换算——见 [pH、Kw、Ka 与 Kb](ph-ka-kb.md#strength-from-ka-and-kb)。

## 例题：由反应得到的缓冲溶液 {#example-buffer-from-a-reaction}

!!! example "题目"
    $0.5\,\text{M}$、1 L 的 $\ce{CH3COOH}$ 与 $0.1\,\text{M}$、1 L 的 $\ce{NaOH}$ 溶液反应。若 $K_a = 1.8\cdot10^{-5}$，溶液的 pH 是多少？

!!! teacher "Ms. Boppana"
    "You can use Henderson–Hasselbalch OR a RICE table. Your choice."

### 方法 1：亨德森–哈塞尔巴尔赫方程 {#method-1-hendersonhasselbalch}

**1. 净离子方程式。** 弱酸与强碱反应（化学计量步骤）：

$$\overset{\text{WA}}{\ce{CH3COOH}} + \overset{\text{SB}}{\ce{OH-}} \ce{->} \ce{CH3COO- + HOH}$$

| | $\ce{CH3COOH}$ (ER) | $\ce{OH-}$ (LR) | $\ce{CH3COO-}$ | $\ce{HOH}$ |
|---|:-:|:-:|:-:|:-:|
| **mol** | 0.5 mol $>$ | 0.1 mol | 0.1 mol | 0.1 mol |
| **剩余** | 0.4 mol | 0 | 0.1 mol | |

**2. 结论陈述**——化学计量步骤的结论（总体积 = 2 L）：

$$[\ce{CH3COOH}] = \frac{0.4\ \text{mol}}{2\ \text{L}} = 0.2\,\text{M} \qquad [\ce{CH3COO-}] = \frac{0.1\ \text{mol}}{2\ \text{L}} = 0.05\,\text{M} \qquad K_a = 1.8\cdot10^{-5}$$

**3. 判断 (ID)。** $\ce{CH3COOH}$ 和 $\ce{CH3COO-}$ 共有醋酸根这一部分——这是**缓冲溶液！**

**4. 亨德森方程。**

$$\text{pH} = -\log(1.8\cdot10^{-5}) + \log\left(\frac{0.05\,\text{M}}{0.2\,\text{M}}\right)$$

$$\text{pH} = \boxed{4.14}$$

### 方法 2：RICE 表 {#method-2-rice-table}

从第 3 步开始（化学计量步骤之后）。

**3. 判断 (ID)。** 题目给的是 $K_a$，所以从**酸**入手。

**4. RICE 表。**

```rice
style: compact
R: "CH3COOH <=> CH3COO- + H+"
I: [0.2M, 0.05M, "0"]
C: [-x, +x, +x]
E: ["$0.2 - x$", "$0.05 + x$", "$x$"]
```

与 0.05 M 和 0.2 M 相比，$x$ 非常小，所以在这两处把它划掉：

$$K_a = 1.8\cdot10^{-5} = \frac{(0.05 + \cancel{x})\,x}{0.2 - \cancel{x}} \qquad x = \frac{1.8\cdot10^{-5}\cdot0.2\,\text{M}}{0.05} = 7.2\cdot10^{-5}\,\text{M} = [\ce{H+}]$$

$$\text{pH} = -\log(x) = -\log(7.2\cdot10^{-5}\,\text{M})$$

$$\text{pH} = \boxed{4.14}$$

两种方法得到的答案相同。 {.star}

## 更多缓冲溶液例题 {#more-buffer-examples}

如果缓冲溶液只是把弱酸（或弱碱）和它的盐混合而成，就不发生反应——跳过化学计量步骤，直接用浓度。

!!! example "例题：HF + NaF 缓冲溶液（两种解法）"
    1 L 溶液中含 2.0 M $\ce{HF}$ 和 1.5 M $\ce{NaF}$。溶液的 pH 是多少？（$\ce{HF}$ 的 $K_a$ $= 7.2\cdot10^{-4}$）

    **1. 方程式。** $\overset{\text{WA}}{\ce{HF}} + \ce{NaF}\ \nrightarrow$——不反应。$\ce{NaF}$ 就是 $\cancel{\ce{Na+}}$（旁观离子）$+\ \ce{F-}$。

    **2. 判断 (ID)。** $\ce{HF}$ 和 $\ce{F-}$ 有同离子 $\ce{F-}$——是**缓冲溶液！**

    $$\overset{\text{A}}{[\ce{HF}]} = 2.0\,\text{M} = \frac{2.0\ \text{mol}}{1\ \text{L}} \qquad \overset{\text{B}}{[\ce{F-}]} = 1.5\,\text{M} = \frac{1.5\ \text{mol}}{1\ \text{L}}$$

    **方法 1：亨德森–哈塞尔巴尔赫方程。**

    $$\text{pH} = -\log(7.2\cdot10^{-4}) + \log\left(\frac{1.5\,\text{M}}{2.0\,\text{M}}\right) = 3.143 + (-0.125)$$

    $$\text{pH} = \boxed{3.02}$$

    **方法 2：RICE 表。** 同离子 $\ce{F-}$ 的起始浓度是 1.5 M，不是 0：

    ```rice
    R: "HF <=> H+ + F-"
    I: [2.0M, "0", 1.5M]
    C: [-x, +x, +x]
    E: ["$2.0 - x$", "$x$", "$1.5 + x$"]
    ```

    $$K_a = 7.2\cdot10^{-4} = \frac{x\,(1.5 + \cancel{x})}{2.0 - \cancel{x}} \qquad x = \frac{7.2\cdot10^{-4}\cdot2.0\,\text{M}}{1.5} = 9.6\cdot10^{-4}\,\text{M} = [\ce{H+}]$$

    $$\text{pH} = -\log(9.6\cdot10^{-4}\,\text{M})$$

    $$\text{pH} = \boxed{3.02}$$

!!! example "例题：弱碱缓冲溶液——NH₃ + NH₄Cl"
    含 0.25 M $\ce{NH3}$ 和 0.30 M $\ce{NH4Cl}$ 的溶液，pH 是多少？（$\ce{NH3}$ 的 $K_b = 1.8\cdot10^{-5}$）

    **1. 反应。** $\overset{\text{WB}}{\ce{NH3}} + \ce{NH4+}\,\cancel{\ce{Cl-}}\ \nrightarrow$——不反应。$\ce{NH3}$ 和 $\ce{NH4+}$ 有共同的部分，所以是**缓冲溶液**——用亨德森–哈塞尔巴尔赫方程。

    **2. 求（$\ce{NH4+}$ 的）$\text{p}K_a$。** 题目给的是 $K_b$，但方程需要 $\text{p}K_a$：

    $$K_a = \frac{1\cdot10^{-14}}{K_b} = \frac{1\cdot10^{-14}}{1.8\cdot10^{-5}} = 5.56\cdot10^{-10} \qquad \text{p}K_a = -\log(5.56\cdot10^{-10}) = 9.26$$

    验算：$\text{p}K_b = -\log(1.8\cdot10^{-5}) = 4.74$，而 $14 - 4.74 = 9.26$。✓

    **3. 亨德森–哈塞尔巴尔赫方程。** Base = $[\ce{NH3}]$ = 0.25 M，Acid = $[\ce{NH4+}]$ = 0.30 M：

    $$\text{pH} = 9.26 + \log\left(\frac{0.25\,\text{M}}{0.30\,\text{M}}\right) = 9.26 - 0.0792$$

    $$\text{pH} = \boxed{9.18} \;\Rightarrow\; \text{碱性}$$

!!! example "例题：醋酸缓冲溶液——CH₃COOH + CH₃COO⁻"
    含 0.25 M $\ce{CH3COO-}$ 和 0.15 M $\ce{CH3COOH}$ 的缓冲溶液，pH 是多少？（$K_a = 1.8\cdot10^{-5}$）

    $$\overset{\text{B}}{[\ce{CH3COO-}]} = 0.25\,\text{M} \qquad \overset{\text{A}}{[\ce{CH3COOH}]} = 0.15\,\text{M} \qquad \text{p}K_a = -\log(1.8\cdot10^{-5}) = 4.745$$

    $$\text{pH} = 4.745 + \log\left(\frac{0.25\,\text{M}}{0.15\,\text{M}}\right) = 4.745 + 0.2218 = 4.966$$

    $$\text{pH} = \boxed{4.97}$$

    碱比酸多，所以 pH 略**高于** $\text{p}K_a$。

## 向缓冲溶液中加入强碱 {#adding-a-strong-base-to-a-buffer}

向缓冲溶液中加入强酸或强碱时，按"由反应得到的缓冲溶液"那道例题的方法来解：**先做化学计量步骤**（SB 与 WA 完全反应），再用剩下的量代入**亨德森–哈塞尔巴尔赫方程**。两种物质处在同一体积中，所以用物质的量（摩尔数）和用物质的量浓度效果一样。

```apparatus
parts:
  - {type: beaker, id: b, fill: 0.6, liquid: clear}
labels:
  - {text: "SB：+ 0.010 mol NaOH", to: b.rim, side: top, arrow: true}
  - {text: "WA：0.40 mol HC2H3O2\nBase：0.40 mol C2H3O2^-", to: b.liquid, side: right}
  - {text: "1 L", to: b.wall_left, side: left}
caption: 1 L 醋酸缓冲溶液，NaOH 反应之前
```

!!! example "例题：向醋酸缓冲溶液中加入 NaOH"
    1 L 缓冲溶液中含 0.40 mol $\ce{HC2H3O2}$ 和 0.40 mol $\ce{C2H3O2-}$（$K_a = 1.8\cdot10^{-5}$）。

    **a)** 缓冲溶液的 pH 是多少？<br>
    **b)** 加入 0.010 mol $\ce{NaOH(s)}$ 后 pH 是多少？（体积不变。）

    **a) 缓冲溶液。** 比值 $\frac{[\text{B}]}{[\text{A}]} = \frac{0.40}{0.40} = 1$，所以 pH = $\text{p}K_a$：

    $$\text{pH} = -\log(1.8\cdot10^{-5}) = \boxed{4.74}$$

    **b) 1. 化学计量步骤。** SB 与 WA 完全反应：

    $$\overset{\text{WA}}{\ce{HC2H3O2}} + \overset{\text{SB}}{\ce{OH-}} \ce{->[stoic step]} \ce{C2H3O2- + HOH}$$

    | | $\ce{HC2H3O2}$ (ER) | $\ce{OH-}$ (LR) | $\ce{C2H3O2-}$ | $\ce{HOH}$ |
    |---|:-:|:-:|:-:|:-:|
    | **mol** | 0.40 mol | 0.010 mol | 0.40 mol | |
    | **变化** | −0.010 mol | −0.010 mol | +0.010 mol | |
    | **剩余** | 0.39 mol | 0 | 0.41 mol | |

    **2. 化学计量步骤的结论**（在 1 L 中）：

    $$[\ce{HC2H3O2}] = \frac{0.39\ \text{mol}}{1\ \text{L}} = 0.39\,\text{M} \qquad [\ce{C2H3O2-}] = \frac{0.40\ \text{mol} + 0.010\ \text{mol}}{1\ \text{L}} = 0.41\,\text{M}$$

    **3. 判断 (ID)。** 仍然是 WA + 它的共轭碱——仍然是**缓冲溶液**。

    **4. 亨德森–哈塞尔巴尔赫方程。**

    $$\text{pH} = -\log(1.8\cdot10^{-5}) + \log\left(\frac{0.41\,\text{M}}{0.39\,\text{M}}\right) = 4.745 + 0.0217$$

    $$\text{pH} = \boxed{4.77}$$

    pH 只从 4.74 变到 4.77。同样 0.010 mol 的 NaOH 如果加到 1 L 纯水中，会得到 $[\ce{OH-}] = 0.010\,\text{M}$，pOH = 2.00，pH = 12.00——足足跳了 5 个 pH 单位。

一点一点地加入强碱，正是滴定弱酸时发生的过程——见[酸碱滴定](titrations.md)。

## 比值的深层含义 {#the-ratios-deep-meaning}

亨德森–哈塞尔巴尔赫方程中的比值其实是**物质的量（摩尔数）**之比，而不只是浓度之比。例如：

$$\frac{[\text{Base}]}{[\text{Acid}]} = 0.347 = \frac{0.347\,\text{M base}}{1\,\text{M acid}} = \frac{0.347\ \text{mol base}}{1\ \text{mol acid}}$$

酸和碱在同一溶液中，体积总是相同的——所以体积会约掉。以 2 M $\ce{H2CO3}$ 与 1.5 M $\ce{NaHCO3}$（1 L）混合为例，加水只改变升数：

$$\text{pH} = \text{p}K_a + \log\left(\frac{1.5\ \text{mol} \,/\, \cancel{(1\ \text{L} + \ce{H2O})}}{2\ \text{mol} \,/\, \cancel{(1\ \text{L} + \ce{H2O})}}\right)$$

向已经配好的缓冲溶液中再加水，不会改变它的 pH。 {.star}

!!! example "例题：向 HF + NaF 缓冲溶液中加入 500 mL 水"
    向 [HF + NaF 缓冲溶液](#more-buffer-examples)（1 L 中含 2.0 mol $\ce{HF}$ 和 1.5 mol $\ce{F-}$）中加入 500 mL 水，pH 会怎样变化？

    $$[\ce{HF}] = \frac{2.0\ \text{mol}}{1\ \text{L} + 0.5\ \text{L}} = 1.33\,\text{M} \qquad [\ce{F-}] = \frac{1.5\ \text{mol}}{1\ \text{L} + 0.5\ \text{L}} = 1.00\,\text{M}$$

    $$\frac{[\text{B}]}{[\text{A}]} = \frac{1.00\,\text{M}}{1.33\,\text{M}} = 0.750 = \frac{1.5\ \text{mol}}{2.0\ \text{mol}}$$

    $\therefore$ 物质的量之比 B/A 保持不变，所以 pH **不变**——仍然是 3.02。
