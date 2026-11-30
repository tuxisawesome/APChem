---
title: 反应商
unit: 3
description: 反应商 Q（在时刻 0 计算），以及如何通过比较 Q 与 K 预测正反应还是逆反应占优势。
sources:
  - {nb: "1", pages: "40-43"}
  - {nb: "class-notes", pages: "15, 17-18, 45, 50"}
dates: ["9/23/26"]
tags: [equilibrium, Q, reaction quotient]
source_hash: 38b1cfe25d1e
---

!!! objective "学生能够"
    定义反应商 (Reaction Quotient, Q)，并能预测正反应还是逆反应占优势。

## 反应商 (Q) {#reaction-quotient-q}

**反应商 (reaction quotient, Q)** 用反应中各物质的**初始浓度 (initial concentrations)** 计算，
计算方法与 K 类似。对于一般反应 $aL + bM \rightleftharpoons cN + dO$：

!!! formula "反应商 Q"
    $$Q = \frac{[N]_0^c\,[O]_0^d}{[L]_0^a\,[M]_0^b}$$

    $[\ ]_0$ = 时刻 0 的浓度，适用于 $aL + bM \rightleftharpoons cN + dO$

对于气体，同样的商也可以用初始分压来写。$Q_p$ 与 $K_p$ 比较，$Q_c$（浓度）与 $K_c$ 比较。

!!! formula "反应商 Qp（气体）"
    $$Q_p = \frac{(P_N)_0^c\,(P_O)_0^d}{(P_L)_0^a\,(P_M)_0^b}$$

    $(P)_0$ = 时刻 0 的分压

Q 在时刻 0 计算，K 在平衡时计算。
{.star}

把两个表达式并排放在一起，它们看起来一样；唯一不同的是测量浓度的时间。

<div class="cols ruled" markdown>
<div markdown>
**Q——在时刻 0**

$$Q = \frac{[N]_0^c\,[O]_0^d}{[L]_0^a\,[M]_0^b}$$
</div>
<div markdown>
**K——在平衡时**

$$K = \frac{[N]_{eq}^c\,[O]_{eq}^d}{[L]_{eq}^a\,[M]_{eq}^b}$$
</div>
</div>

Q 和 K 都是**浓度之比**，所以可以直接比较。

## 比较 Q 与 K：三种情况 {#comparing-q-and-k-three-cases}

比较 Q 与 K，就能知道反应要向哪个方向进行才能达到平衡 (equilibrium)。把产物记作 $[P]$，反应物记作 $[R]$：

| 情况 | 与平衡状态相比 | 含义 | 哪个反应占优势 |
|---|---|---|---|
| ① $Q < K$ | $\dfrac{[P]_0}{[R]_0} < \dfrac{[P]_{eq}}{[R]_{eq}}$：产物较少，反应物较多 | 与平衡时相比，初始状态 (Q) 中反应物相对于产物更多。反应物发生反应以达到平衡。 | **正**反应占优势（更快） |
| ② $Q > K$ | $\dfrac{[P]_0}{[R]_0} > \dfrac{[P]_{eq}}{[R]_{eq}}$：产物较多，反应物较少 | 与平衡时相比，初始状态 (Q) 中产物相对于反应物更多。产物发生逆反应以达到平衡（直到 $Q = K$）。 | **逆**反应占优势（更快） |
| ③ $Q = K$ | $\dfrac{[P]_0}{[R]_0} = \dfrac{[P]_{eq}}{[R]_{eq}}$ | 正反应和逆反应以相同的速率进行。 | 都不占优势：反应已经处于平衡 |

Q 总是向 K 靠近。Q 小就要变大（生成产物）；Q 大就要变小（消耗产物）。

```graph
size: [320, 80]
axes: none
x: {min: 0, max: 10}
y: {min: 0, max: 2}
curves:
  - {points: [[0, 1], [10, 1]], smooth: false, color: ink, label_at: none}
annotations:
  - vline: 5
    text: "K（平衡）"
  - arrow: {from: [0.6, 1.35], to: [4.6, 1.35]}
  - arrow: {from: [9.4, 1.35], to: [5.4, 1.35]}
  - text: "Q < K：正向"
    at: [2.6, 1.6]
  - text: "Q > K：逆向"
    at: [7.4, 1.6]
  - text: "产物较少"
    at: [2.6, 0.35]
  - text: "产物较多"
    at: [7.4, 0.35]
caption: Q 向 K 移动——Q < K 时正向，Q > K 时逆向。
```

Q > K 意味着分子大 = 产物多，所以产物发生反应（逆反应），直到 Q = K。
{.star}

## 预测反应方向 {#predicting-the-direction-of-a-reaction}

要预测反应方向，先用起始浓度算出 Q，再与 K 比较。

!!! example "例题：300°C 时的合成氨"
    $$\ce{N2(g) + 3H2(g) <=> 2NH3} \qquad K_c = 0.052$$

    当 $\ce{NH3}$、$\ce{N2}$ 和 $\ce{H2}$ 的初始浓度分别为 0.001M、0.0001M 和 0.002M 时，
    预测反应将向哪个方向进行以达到平衡。

    $$Q = \frac{[\ce{NH3}]_0^2}{[\ce{N2}]_0\,[\ce{H2}]_0^3} = \frac{[0.001]^2}{[0.0001]\,[0.002]^3}$$

    $$Q = 1.25\cdot10^{6} > K = 0.052$$

    因为 $Q > K$，所以**逆反应占优势**。分子大（$\ce{NH3}$ 远多于平衡时），所以 $\ce{NH3}$ 分解成
    $\ce{N2}$ 和 $\ce{H2}$，直到 $Q = K$。

!!! example "例题：Q < K"
    同一个反应、同一温度（$K_c = 0.052$），但这次初始浓度为 0.50M $\ce{N2}$、0.40M $\ce{H2}$ 和
    0.0010M $\ce{NH3}$。

    $$Q = \frac{[\ce{NH3}]_0^2}{[\ce{N2}]_0\,[\ce{H2}]_0^3} = \frac{(0.0010)^2}{(0.50)\,(0.40)^3} = \frac{1.0\cdot10^{-6}}{0.032}$$

    $$Q = 3.1\cdot10^{-5} < K = 0.052$$

    因为 $Q < K$，所以**正反应占优势**：$\ce{N2}$ 和 $\ce{H2}$ 反应生成更多 $\ce{NH3}$。

!!! example "例题：Q = K"
    在某一温度下，$\ce{N2O4(g) <=> 2NO2(g)}$ 的 $K_c = 0.020$。一个烧瓶中含有
    0.080M $\ce{N2O4}$ 和 0.040M $\ce{NO2}$。

    $$Q = \frac{[\ce{NO2}]_0^2}{[\ce{N2O4}]_0} = \frac{(0.040)^2}{0.080} = \frac{0.0016}{0.080} = 0.020$$

    因为 $Q = K$，所以混合物**已经处于平衡**：各浓度不会再变化。

## 用 Q 解释勒夏特列原理 {#q-explains-le-chatelier}

对处于平衡的反应施加干扰 (stress)会改变 Q（对温度而言则改变 K）。随后反应发生移动，直到再次
Q = K，这正是[勒夏特列原理 (Le Chatelier's principle)](le-chatelier.md) 所预测的。以
$\ce{N2(g) + 3H2(g) <=> 2NH3(g)}$ 为例，从平衡状态开始：

| 干扰 | Q 怎样变化 | 移动方向 |
|---|---|---|
| 加入 $\ce{N2}$ 或 $\ce{H2}$ | 分母变大，所以 $Q < K$ | 正向 |
| 移走 $\ce{NH3}$ | 分子变小，所以 $Q < K$ | 正向 |
| 加入 $\ce{NH3}$ | 分子变大，所以 $Q > K$ | 逆向 |
| 体积减半（压强增大） | 每个 $[\ ]$ 都加倍，所以 $Q$ 乘以 $\dfrac{2^2}{2\cdot2^3} = \dfrac{1}{4}$，$Q < K$ | 正向 |
| 改变温度 | Q 不变，但 **K** 改变 | 向新的 K 移动 |
