---
title: RICE 表
unit: 3
description: 什么时候用 RICE 表，以及怎样列表、求解并用它求 Kc（PCl5 例题），另有涉及系数、压强以及用 K 求 x 的练习。
sources:
  - {nb: "1", pages: "43-46"}
  - {nb: "class-notes", pages: "23, 28-29, 51"}
dates: ["9/23/26", "9/24/26"]
tags: [equilibrium, RICE, Kc]
source_hash: 527b97bce530
---

## 什么时候用 RICE 表 {#when-to-use-a-rice-table}

**RICE 表 (RICE table)**（Reaction 反应、Initial 初始、Change 变化、Equilibrium 平衡）用来记录每个浓度在达到平衡的
过程中如何变化。题目中要留意这些关键词：

**初始 $[\ ]$ (Initial)**
:   反应开始之前的浓度，$[X]_0$。

**$[\ ]$ 的变化 (Change)**
:   每个浓度增加或减少了多少，用 $x$ 表示。

**平衡 $[\ ]$ (Equilibrium)**
:   反应稳定下来之后的浓度，$[X]_{eq}$。

在题目中，如果遇到上面三个词中的**两个**，就用 RICE 表。

RICE 表以**物质的量浓度 (molarity)**（M）来整理数据。对于气体，也可以填入**分压 (partial pressures)**（atm），
并用它来求 $K_p$，所以各行标注为 (M)(P)。

!!! teacher "Ms. Boppana"
    "What you serve on your plate is how much you eat."

## 例题详解：PCl₅ 的分解 {#worked-example-pcl5-decomposition}

这道题给出了初始的量和一个平衡时的量，也就是三个关键词中的两个，所以用 RICE 表求解。

!!! example "题目"
    气态 $\ce{PCl5}$ 按反应 $\ce{PCl5(g) <=> PCl3(g) + Cl2(g)}$ 分解。在 300K 时，一个 2L 的烧瓶中
    **初始**含有 0.00435 mol $\ce{PCl3}$ 和 0.298 mol $\ce{PCl5}$。反应体系达到**平衡**后，测得烧瓶中有
    0.002 mol $\ce{Cl2}$。

    - **a)** 计算所有物质的平衡浓度。
    - **b)** 计算 $K_c$。

### 第 1 步：计算物质的量浓度 {#step-1-calculate-molarity}

表中需要的是浓度，而不是摩尔数，所以把每个量除以 2 L 的体积：

$$[\ce{PCl3}]_0 = \frac{0.00435\ \text{mol}}{2\ \text{L}} = 0.002175\text{M}$$

$$[\ce{PCl5}]_0 = \frac{0.298\ \text{mol}}{2\ \text{L}} = 0.149\text{M}$$

$\ce{Cl2}$ 是**在平衡时**测得的，所以它的物质的量浓度填在 E 行：

$$[\ce{Cl2}]_{eq} = \frac{0.002\ \text{mol}}{2\ \text{L}} = 0.001\text{M}$$

### 第 2 步：列出 RICE 表 {#step-2-set-up-the-rice-table}

先填入已知的量：各初始浓度和平衡时的 $[\ce{Cl2}]$。

```rice
R: "1PCl5 <=> 1PCl3 + 1Cl2"
I: [0.149M, 0.002175M, ""]
C: ["", "", ""]
E: ["", "", 0.001M]
labels:
  I: "初始 [ ]"
  C: "C"
  E: "平衡"
```

然后用 $x$ 填写变化行。起始时没有 $\ce{Cl2}$，所以它的初始值是 0M。

```rice
R: "1PCl5 <=> 1PCl3 + Cl2"
I: [0.149M, 0.002175M, 0M]
C: ["*−xM", "+xM", "+xM"]
E: ["", "", 0.001M]
labels:
  I: "初始 [ ] (M)(P)"
  C: "变化 (x)"
  E: "平衡 [ ] (M)(P)"
note: "* 负号表示参与反应/消失"
```

### 第 3 步：解开这道谜题 {#step-3-solve-the-puzzle}

用起始值和最终值都已知的那一列求出 $x$，再把其余各格填满。

- 因为 $0\text{M} + x\text{M} = 0.001\text{M}$，所以 $x = 0.001\text{M}$。
- 每个系数都是 1，所以每个变化量都是 $1\cdot x = 0.001\text{M}$：$\ce{PCl5}$ 为 $-0.001\text{M}$（参与反应），
  $\ce{PCl3}$ 和 $\ce{Cl2}$ 为 $+0.001\text{M}$（生成）。
- 把每一列从上往下相加，完成表格：
  $0.149\text{M} - 0.001\text{M} = 0.148\text{M}$，
  $0.002175\text{M} + 0.001\text{M} = 0.003175\text{M}$。

```rice
style: compact
R: "1PCl5 <=> 1PCl3 + Cl2"
I: [0.149M, 0.002175M, 0M]
C: [-xM, +xM, +xM]
E: [0.148M, 0.003175M, 0.001M]
```

$$[\ce{PCl5}]_{eq} = 0.148\text{M} \qquad [\ce{PCl3}]_{eq} = 0.003175\text{M}$$

### 第 4 步：求 Kc {#step-4-solve-for-kc}

把各平衡浓度代入 $K_c$ 表达式。

!!! formula "PCl₅ ⇌ PCl₃ + Cl₂ 的 Kc"
    $$K_c = \frac{[\ce{Cl2}]\,[\ce{PCl3}]}{[\ce{PCl5}]}$$

$$K_c = \frac{0.001\text{M}\cdot0.003175\text{M}}{0.148\text{M}}\ ;\quad K_c = 2.145\cdot10^{-5}$$

**答案：**

- **a)** $[\ce{PCl5}]_{eq} = 0.148\text{M}$，$[\ce{PCl3}]_{eq} = 0.003175\text{M}$，
  $[\ce{Cl2}]_{eq} = 0.001\text{M}$
- **b)** $K_c = 2.145\cdot10^{-5}$（没有单位）。K 远小于 1，所以在 300K 时混合物中主要是 $\ce{PCl5}$：
  有利于反应物。

## RICE 解题步骤 {#the-rice-recipe}

每道 RICE 题都按照和 PCl₅ 例题相同的步骤来做。

1. **换算成物质的量浓度：** 摩尔数除以升数（求 $K_p$ 时则用以 atm 为单位的分压）。
2. **R：** 写出配平的反应方程式，写出每个系数，包括 1。
3. **I：** 填入各初始浓度。起始时不存在的物质为 0M。
4. **C：** 把每个变化量写成 $x$ 乘以系数。正向进行时，反应物取 $-$（消失），产物取 $+$（生成）。
   如果两边起始时都有物质，先[比较 Q 与 K](reaction-quotient.md) 来确定方向。
5. **E：** 把每一列从上往下相加。
6. **求 x：** 用起始值和最终值都已知的那一列；如果给出了 K，就把 E 行代入 K。
7. **把 E 行代入 K 的表达式。**

!!! formula "RICE 表的各列"
    $$[X]_{eq} = [X]_0 + \text{变化量}$$

    $$\text{变化量} = \pm(\text{系数})\cdot x$$

    参与反应（消失）的物质取 $-$，生成的物质取 $+$。

## 更多 RICE 练习 {#more-rice-practice}

这些题目用的是同样的步骤，只是系数不为 1、用压强代替物质的量浓度，或者给出 K 而不是某个平衡时的量。

!!! example "例题：系数为 2"
    一个 1.00L 的烧瓶中初始含有 0.100 mol $\ce{N2O4}$，没有 $\ce{NO2}$。平衡时，
    $[\ce{NO2}] = 0.040\text{M}$。求 $\ce{N2O4(g) <=> 2NO2(g)}$ 的 $K_c$。

    **物质的量浓度：** $[\ce{N2O4}]_0 = \dfrac{0.100\ \text{mol}}{1.00\ \text{L}} = 0.100\text{M}$

    ```rice
    R: "1N2O4 <=> 2NO2"
    I: [0.100M, 0M]
    C: [-xM, +2xM]
    E: ["$0.100 - x$", 0.040M]
    ```

    **用 $\ce{NO2}$ 那一列求 x：** $0\text{M} + 2x = 0.040\text{M}$，所以
    $x = 0.020\text{M}$。系数 2 表示 $\ce{NO2}$ 生成的速度是 $\ce{N2O4}$ 消失速度的两倍。

    $$[\ce{N2O4}]_{eq} = 0.100\text{M} - 0.020\text{M} = 0.080\text{M}$$

    $$K_c = \frac{[\ce{NO2}]^2}{[\ce{N2O4}]} = \frac{(0.040\text{M})^2}{0.080\text{M}}\ ;\quad K_c = 0.020$$

!!! example "例题：用压强列 RICE 表 (Kp)"
    一个烧瓶中充入 1.00 atm 的 $\ce{SO3}$ 气体。它按
    $\ce{2SO3(g) <=> 2SO2(g) + O2(g)}$ 分解。平衡时，$P_{\ce{O2}} = 0.10\ \text{atm}$。求
    $K_p$。

    数据是压强，所以表格以 atm 为单位填写。

    ```rice
    R: "2SO3 <=> 2SO2 + 1O2"
    I: [1.00 atm, 0 atm, 0 atm]
    C: [-2x atm, +2x atm, +x atm]
    E: ["$1.00 - 2x$", "$2x$", 0.10 atm]
    labels:
      I: "初始 (P)"
      C: "变化 (x)"
      E: "平衡 (P)"
    ```

    **用 $\ce{O2}$ 那一列求 x：** $0\ \text{atm} + x = 0.10\ \text{atm}$，所以
    $x = 0.10\ \text{atm}$。

    $$P_{\ce{SO3}} = 1.00\ \text{atm} - 2(0.10\ \text{atm}) = 0.80\ \text{atm} \qquad P_{\ce{SO2}} = 2(0.10\ \text{atm}) = 0.20\ \text{atm}$$

    $$K_p = \frac{(P_{\ce{SO2}})^2\cdot(P_{\ce{O2}})}{(P_{\ce{SO3}})^2} = \frac{(0.20)^2\cdot(0.10)}{(0.80)^2}\ ;\quad K_p = 6.25\cdot10^{-3}$$

!!! example "例题：用 K 求 x"
    在某一温度下，$\ce{H2(g) + I2(g) <=> 2HI(g)}$ 的 $K_c = 64$。烧瓶中起始有
    0.50M $\ce{H2}$、0.50M $\ce{I2}$，没有 $\ce{HI}$。求所有的平衡浓度。

    题目没有给出任何平衡时的量，所以 E 行保留用 $x$ 表示，再用 K 把它求出来。

    ```rice
    style: compact
    R: "1H2 + 1I2 <=> 2HI"
    I: [0.50M, 0.50M, 0M]
    C: [-xM, -xM, +2xM]
    E: ["$0.50 - x$", "$0.50 - x$", "$2x$"]
    ```

    $$K_c = \frac{[\ce{HI}]^2}{[\ce{H2}]\cdot[\ce{I2}]} = \frac{(2x)^2}{(0.50 - x)(0.50 - x)} = 64$$

    两边都是完全平方，所以两边同时开平方：

    $$\frac{2x}{0.50 - x} = 8 \quad\Rightarrow\quad 2x = 4.0 - 8x \quad\Rightarrow\quad 10x = 4.0 \quad\Rightarrow\quad x = 0.40\text{M}$$

    $$[\ce{H2}]_{eq} = [\ce{I2}]_{eq} = 0.50\text{M} - 0.40\text{M} = 0.10\text{M} \qquad [\ce{HI}]_{eq} = 2(0.40\text{M}) = 0.80\text{M}$$

    **验算：** $\dfrac{(0.80)^2}{(0.10)(0.10)} = \dfrac{0.64}{0.010} = 64\ \checkmark$

!!! example "例题：反应逆向进行时"
    同一个反应（$K_c = 64$），但烧瓶中起始只有 1.00M $\ce{HI}$。

    起始时没有反应物，Q 的分母为 0，所以 Q 非常大，$Q > K$：**逆**反应占优势。变化行中的符号反过来：
    $\ce{HI}$ 消失（$-$），而 $\ce{H2}$ 和 $\ce{I2}$ 生成（$+$）。

    ```rice
    style: compact
    R: "1H2 + 1I2 <=> 2HI"
    I: [0M, 0M, 1.00M]
    C: [+xM, +xM, -2xM]
    E: ["$x$", "$x$", "$1.00 - 2x$"]
    ```

    $$\frac{(1.00 - 2x)^2}{x\cdot x} = 64 \quad\Rightarrow\quad \frac{1.00 - 2x}{x} = 8 \quad\Rightarrow\quad 1.00 = 10x \quad\Rightarrow\quad x = 0.10\text{M}$$

    $$[\ce{H2}]_{eq} = [\ce{I2}]_{eq} = 0.10\text{M} \qquad [\ce{HI}]_{eq} = 1.00\text{M} - 2(0.10\text{M}) = 0.80\text{M}$$

    这与上一道例题是**同一个平衡**：1.00M $\ce{HI}$ 所含的原子与 0.50M $\ce{H2}$ + 0.50M $\ce{I2}$
    完全相同，所以从任何一边出发都会达到同一个平衡。
