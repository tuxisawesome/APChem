---
title: 计算 pH
unit: 4
description: 求强酸、二元酸和弱碱 pH 的分步方法——包括标记、化学计量步和平衡（RICE）步。
sources:
  - {nb: "1", pages: "67-70"}
dates: ["10/13/26"]
tags: [pH, pOH, strong acids, weak bases, diprotic acids, RICE, tagging]
source_hash: fb9a6ea5a5a7
---

每道 pH 题都遵循同样的结构：**写出带标记的方程式**，然后 **计算**。
解题过程必须完全按照这种方式写出来。

--8<-- "grading-rules.md"

## 标记 {#tags}

每个物种和箭头上方都要写一个 **标记 (tag)**，让读者看出这是哪一类步骤。

**强酸 / 强碱 (SA / SB)**
:   强酸 (strong acid) / 强碱 (strong base)——完全反应，用单箭头（$\rightarrow$）。

**弱酸 / 弱碱 (WA / WB)**
:   弱酸 (weak acid) / 弱碱 (weak base)——部分电离，用双箭头（$\rightleftharpoons$）。

**化学计量步 (stoic step)**
:   写在单箭头上方：化学计量 (stoichiometry) 步骤（各物质的量直接按比例换算过去）。

**平衡步 (EQ step)**
:   写在双箭头上方，下面配 **RICE 表**：用 $K_a$ 或 $K_b$ 求解的化学平衡步骤。

## 强酸 {#strong-acid}

!!! example "例题 1：0.1 M HCl 溶液的 pH 是多少？"
    **1. 方程式（及标记）。** 标记写在物种和箭头的上方。

    $$\underset{0.1\,\text{M}}{\overset{\text{SA}}{\ce{1HCl}}} \ce{->[stoic step]} \underset{0.1\,\text{M}}{\ce{1H+}} + \underset{0.1\,\text{M}}{\ce{1Cl-}} \qquad [\ce{H+}] = 0.1\,\text{M}$$

    **2. 计算 pH。**

    $$[\ce{H+}] = 0.1\,\text{M}$$

    $$\text{pH} = -\log[\ce{H+}] = -\log(0.1)$$

    $$\text{pH} = \boxed{1.00}$$

**必须按这种方式写出全部过程！** {.star}

## 二元酸 {#diprotic-acid}

像 $\ce{H2SO4}$ 这样的二元酸 (diprotic acid) 分两步给出质子：第一步是强的（化学计量），
第二步是弱的（化学平衡）。

!!! example "例题 2：0.2 M H₂SO₄ 的 pH 是多少？"
    **1. 方程式。**

    ① 第一个质子完全脱去：

    $$\underset{0.2\,\text{M}}{\overset{\text{SA}}{\ce{1H2SO4}}} \ce{->[stoic step]} \underset{0.2\,\text{M}}{\ce{1H+}} + \underset{0.2\,\text{M}}{\ce{1HSO4-}}$$

    $$[\ce{H+}] = 0.2\,\text{M}, \quad [\ce{HSO4-}] = 0.2\,\text{M}$$

    ② 第二个质子是一个化学平衡：

    $$\overset{\text{WA}}{\ce{HSO4-}} \ce{<=>[EQ step][RICE table]} \ce{H+ + SO4^2-}$$

    **EQ 步需要 $K_a$ 值，而题目中可能不会给出！** 要在课本里查：$K_a = 1.2\cdot10^{-2}$。

    ```rice
    style: compact
    R: "HSO4- <=> H+ + SO4^2-"
    I: [0.2M, 0.2M, "0"]
    C: [-x, +x, +x]
    E: ["$0.2 - x$", "$0.2 + x$", "$x$"]
    ```

    $$K_a = 1.2\cdot10^{-2} = \frac{(0.2 + x)(x)}{0.2 - x}$$

    忽略 0.2 旁边的 $+x$ 和 $-x$（它们很小），所以 $x = 0.012$。

    **2. 求解。** $[\ce{H+}]$ 来自两步——第 1 步的 0.2 M 加上第 2 步的 $x$：

    $$[\ce{H+}] = 0.2 + x = 0.2 + 0.012 = 0.212\,\text{M}$$

    $$\text{pH} = -\log[\ce{H+}] = -\log(0.212)$$

    $$\text{pH} = \boxed{0.674}$$

## 弱碱 {#weak-base}

弱碱 (weak base) 与水（HOH）反应生成 $\ce{OH-}$，所以需要 EQ 步、RICE 表和 $K_b$。

!!! example "例题 3：0.3 M NH₃ 溶液的 pH 是多少？（Kₐ = 1.8·10⁻⁵）"
    **1. 方程式。**

    $$\underset{(aq)}{\overset{\text{WB}}{\ce{NH3}}} \ce{<=>[HOH, EQ step][RICE table]} \ce{NH4+ + (OH)-}$$

    ```rice
    style: compact
    R: "NH3 <=> NH4+ + (OH)-"
    I: [0.3M, "0", "0"]
    C: [-x, +x, +x]
    E: ["$0.3 - x$", "$x$", "$x = [\\ce{OH-}]$"]
    ```

    **2. 把 $K_a$ 换算成 $K_b$。** 题目给的是 $K_a$，但求 $\ce{OH-}$ 需要 $K_b$：

    $$K_b = \frac{1\cdot10^{-14}}{K_a} = \frac{1\cdot10^{-14}}{1.8\cdot10^{-5}} = 5.55\cdot10^{-10}$$

    **3. 求解。**

    $$K_b = 5.55\cdot10^{-10} = \frac{x^2}{0.3 - x} \qquad x = 1.29\cdot10^{-5}\,\text{M} = [\ce{OH-}]$$

    $$\text{pOH} = -\log[\ce{OH-}] = -\log(1.29\cdot10^{-5}) = 4.89$$

    $$\text{pH} = 14 - 4.89 = \boxed{9.11} \;\Rightarrow\; \text{碱性}$$

!!! formula "由 Ka 求 Kb"
    $$K_b = \frac{1\cdot10^{-14}}{K_a}$$
