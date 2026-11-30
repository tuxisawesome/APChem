---
title: 强酸与弱酸、中和反应
unit: 2
description: 强酸与弱酸的区别（单向 → 与双向 ⇌）、以醋酸为例的物质的量浓度计算、以酸泄漏为例的中和反应，以及反应类型总结。
sources:
  - {nb: "1", pages: "15-17"}
  - {nb: "class-notes", pages: "22, 26, 94"}
dates: ["9/2/26"]
tags: [acids, strong acid, weak acid, molarity, neutralization, reaction types]
source_hash: 3fd57d8c81ce
---

## 强酸与弱酸 {#strong-vs-weak-acids}

酸是按照它们在**水溶液 (aqueous solution)**（即以水为溶剂的溶液）中**电离 (ionize)**（分解成离子）的程度来分类的。在水溶液中，**强酸 (strong acid)** 完全解离成离子；弱酸 (weak acid) 只部分解离。

<div class="tchart" markdown>
<div markdown>
**强酸**

- 在水溶液中 **100% 电离**。
    - 稀 HCl（HCl 溶液）100% 电离。
    - 浓 HCl 不会解离。
- 反应只朝**一个方向**进行（$\rightarrow$）。

!!! formula "强酸的电离（单向）"
    $$\ce{HCl(aq) -> H+ + Cl-}$$

</div>
<div markdown>
**弱酸**

- 在水溶液中**部分电离**。
- 反应朝**两个方向**进行（$\rightleftharpoons$）。

!!! formula "弱酸的电离（双向）"
    $$\ce{HF(aq) <=> H+ + F-}$$

</div>
</div>

### 浓溶液与稀溶液 {#concentrated-vs-dilute}

一种物质是否会分解成离子，取决于它周围有多少水。

| 溶液 | 会分解成离子吗？ |
|---|---|
| **浓 (concentrated)** | 不会 |
| **稀 (dilute)** | 会 |

浓的固体、液体和气体不会解离。 {.star}

只有溶液中的离子化合物才可能解离（也可能不解离）。 {.star}

## 物质的量浓度 {#molarity}

**物质的量浓度 (molarity)**（"摩尔浓度"，单位 M）衡量溶液的浓度：每升溶液中所含溶质的摩尔数。

!!! formula "物质的量浓度"
    $$\text{Molar}\ (M) = \frac{\text{mol}}{\text{L sln}}$$
    例如，$18M = \dfrac{18\ \text{mol}}{1\ \text{L}}$。

    变形可得：$\text{mol} = M\cdot \text{L}$ 以及 $\text{L} = \dfrac{\text{mol}}{M}$。

物质的量浓度的题目通常把两个换算串在一起：克 ↔ 摩尔（用摩尔质量）以及摩尔 ↔ 升（用物质的量浓度）。一定要先把 mL 换算成 L。

!!! example "例题：醋酸溶液的物质的量浓度"
    **题目：** 将 22 g 醋酸 $\ce{CH3COOH}$（摩尔质量 = 60 g/mol）溶解，配成 250 mL 溶液。它的物质的量浓度是多少？

    $$\text{mol}\ \ce{CH3COOH} = \frac{22\ \cancel{\text{g}}}{60\ \cancel{\text{g}}/\text{mol}} = 0.367\ \text{mol}$$

    $$M = \frac{\text{mol}}{\text{L}} = \frac{0.367\ \text{mol}}{0.250\ \text{L}} = \boxed{1.47\ M}$$

!!! example "例题：由物质的量浓度求溶质的克数"
    **题目：** 30.0 mL 2.5 M 的醋酸（$60.05\ \text{g/mol}$）溶液中含有多少克醋酸？

    $$\text{mol} = M\cdot\text{L} = 2.5\ \frac{\text{mol}}{\cancel{\text{L}}}\cdot 0.0300\ \cancel{\text{L}} = 0.075\ \text{mol}$$

    $$\text{g} = \text{mol}\cdot(\text{摩尔质量}) = 0.075\ \cancel{\text{mol}}\cdot 60.05\ \frac{\text{g}}{\cancel{\text{mol}}} = \boxed{4.50\ \text{g}}$$

醋酸是一种**弱酸**（它不在强酸列表中），所以和 HF 一样，它的溶液只部分电离，反应朝两个方向进行（⇌）。

## 中和反应 {#neutralization}

酸和碱会相互抵消。

**中和 (neutralize)**
:   使溶液变成中性。

!!! formula "中和反应"
    $$\text{酸} + \text{碱} \rightarrow \text{盐} + \text{水}$$

!!! example "例题：用小苏打中和泄漏的酸"
    一名学生不小心把一瓶 1.00 L、18.0 M 的浓硫酸（$\ce{H2SO4}$）洒在了实验室的地板上。这名学生试图把一盒 5.00 kg 的小苏打（碳酸氢钠，$\ce{NaHCO3}$）倒在酸上来中和泄漏的酸。

    **已知条件：**

    | 物质 | 已知信息 | 摩尔数 |
    |---|---|---|
    | $\ce{H2SO4}$ | 1 L，18M | $1\ \text{L} \cdot \dfrac{18\ \text{mol}}{1\ \text{L}} = 18\ \text{mol}\ \ce{H2SO4}$ |
    | $\ce{NaHCO3}$ | 5000 g 固体（浓） | 在第 3 步中求出 |

    **第 1 步——交换搭档。** $\ce{H+}$ 与 $\ce{Na+}$ 交换位置，于是它最终和 $\ce{(HCO3)-}$ 结合在一起：

    ```lewis
    items:
      - {id: h, text: "H^+"}
      - {text: "(SO4)^{2−}"}
      - op: "+"
      - {text: "Na^+"}
      - {id: hco3, text: "(HCO3)^-"}
    arrows:
      - {from: h, to: hco3, bend: -40}
    ```

    $$\ce{Na+}\ \ce{(SO4)^2-} + \ce{H+}\ \ce{(HCO3)-}$$
    $$\ce{Na2SO4 + H2CO3}$$

    **第 2 步——配平方程式。**

    $$\ce{1H2SO4 + 2NaHCO3 -> Na2SO4 + 2H2CO3}$$

    **第 3 步——求小苏打的摩尔数。** 碳酸氢钠的摩尔质量是 $84.008\ \text{g/mol}$。

    $$\text{mol}\ \ce{NaHCO3}:\quad 5000\ \text{g} \cdot \frac{1\ \text{mol}}{84.008\ \text{g}} = 59.52\ \text{mol}$$

    **第 4 步——利用 1 : 2 的摩尔比。**

    $$18\ \text{mol}\ \ce{H2SO4} \cdot \frac{2\ \text{mol}\ \ce{NaHCO3}}{1\ \text{mol}\ \ce{H2SO4}} = 36\ \text{mol}\ \ce{NaHCO3}$$

    $$59.52\ \text{mol} - 36\ \text{mol} = 23.5\ \text{mol}$$

    $\therefore$ 消耗了 36 mol $\ce{NaHCO3}$，剩下 23.5 mol 没有用到。

!!! example "例题：碳酸钙的同类反应"
    碳酸钙以同样的方式中和硫酸：搭档互换。

    $$\ce{CaCO3 + H2SO4 -> CaSO4 + H2CO3}$$
    $$\ce{Ca^2+}\ \ce{(CO3)^2-} + \ce{2H+}\ \ce{(SO4)^2-} \rightarrow \ce{CaSO4 + H2CO3}$$

## 反应类型总结 {#reaction-types-key}

笔记本里用方框画出了四种基本反应类型。用字母代替方框，它们是：

!!! formula "反应类型（通式）"
    | 通式 | 类型 |
    |---|---|
    | $A + B \rightarrow AB$ | **化合反应 (synthesis)** |
    | $AB \rightarrow A + B$ | **分解反应 (decomposition)** |
    | $AB + C \rightarrow CB + A$ | **单置换反应 (single replacement)** |
    | $AB + CD \rightarrow AD + CB$ | **复分解反应 (double replacement)** |
