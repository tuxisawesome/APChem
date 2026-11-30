---
title: 化学平衡
unit: 3
description: 什么是化学平衡（正反应速率 = 逆反应速率）、表示平衡的图像、如何写出 Kc 和 Kp 表达式，以及 K 的大小说明了什么。
sources:
  - {nb: "1", pages: "34-37"}
  - {nb: "class-notes", pages: "30, 32-37, 43, 51"}
dates: ["9/22/26"]
tags: [equilibrium, Kc, Kp, activity]
source_hash: 740213bf953c
---

!!! objective "学生能够"
    定义化学反应的平衡状态，并能在几种不同条件下推导出平衡常数 (equilibrium constant)
    （$K_c$ 或 $K_p$）的表达式。

## 什么是化学平衡？ {#what-is-chemical-equilibrium}

可逆反应 (reversible reaction) 会同时向两个方向进行。课堂上用的例子是四氧化二氮分解成二氧化氮
（同时 NO₂ 又重新结合成 N₂O₄）：

$$\ce{N2O4(g) <=> 2NO2(g)}$$

双箭头其实是两个半箭头：

**$\rightharpoonup$ 上半箭头 (top half-arrow)**
:   表示**正反应 (forward reaction)**（反应物生成产物）。

**$\leftharpoondown$ 下半箭头 (bottom half-arrow)**
:   表示**逆反应 (reverse reaction)**（产物生成反应物）。

当正反应速率等于逆反应速率时，化学反应就建立了**化学平衡 (equilibrium)**。

!!! formula "平衡条件"
    $$\text{正反应速率} = \text{逆反应速率}$$

平衡是**动态的 (dynamic)**：两个反应始终都在进行。各物质的量之所以不再变化，只是因为
$\ce{NO2}$ 生成的速度和消耗的速度恰好相等。

常见误区：平衡时，产物浓度 $\neq$ 反应物浓度——各浓度**并不**相等。
{.star}

<div class="tchart" markdown>
<div markdown>
**平衡时成立的说法**

- 正反应速率 $=$ 逆反应速率
- 各浓度保持**恒定**（不再变化）
- 两个反应仍在进行
</div>
<div markdown>
**平衡时不成立的说法（常见误区）**

- 反应物浓度 $[R]$ $=$ 产物浓度 $[P]$
- 反应已经停止
</div>
</div>

## 表示平衡的图像 {#graphs-that-show-equilibrium}

下面两张草图表示同一个反应（$\ce{N2O4(g) <=> 2NO2(g)}$）达到平衡的过程。两张图中，$[\ ]$ 都表示
**浓度 (concentration)**。

<div class="cols" markdown>
<div markdown>

```graph
x: {label: t}
y: {label: 浓度, min: 0, max: 1}
curves:
  - {points: [[0, .95], [0.8, .62], [2, .45], [4.5, .37], [10, .36]], label: "[N2O4]", label_at: start, color: 1}
  - {points: [[0, 0], [0.6, .32], [1.6, .5], [4, .6], [10, .62]], label: "[NO2]", label_at: start, color: 2}
annotations:
  - span: {x: 8.3, from: .36, to: .62}
    text: 平衡
caption: 浓度 vs. t
```

</div>
<div markdown>

```graph
x: {label: t}
y: {label: 速率, min: 0, max: 1}
curves:
  - {points: [[0, .92], [1.5, .68], [3.5, .52], [6, .465], [10, .46]], label: "N2O4", label_at: start, color: 1}
  - {points: [[0, .02], [2, .24], [4.5, .39], [7, .455], [10, .46]], label: "NO2", label_at: start, color: 2}
annotations:
  - callout: {at: [7.6, .78], to: [8.4, .47]}
    text: "平衡\n速率相等"
caption: 速率 vs. t
```

</div>
</div>

- 在**浓度图**中，$[\ce{N2O4}]$ 起始很高，$[\ce{NO2}]$ 从零开始。两条曲线最后都趋于平稳，但高度不同：
  平衡时各浓度不再变化，但并不相等（$[\ ]_P \neq [\ ]_R$）。
- 在**速率图**中，正反应速率下降、逆反应速率上升，直到两者相遇。曲线汇合处两个速率相等，这就是平衡。

## 定量描述平衡 {#measuring-equilibrium-quantitatively}

要用数字描述平衡，我们用浓度（溶液）或压强（气体）。

!!! formula "浓度 [ ] 与压强 (P)"
    $[\ ]$ = 以物质的量浓度 (Molarity) 表示的浓度 $(M) = \dfrac{mol}{L}$

    $(P)$ = 气体的压强

!!! formula "活度 (activity)"
    $$\text{活度} = \frac{[\ ]}{1M},\ \ \frac{P}{1\,atm}$$

    固体和液体：活度 $= 1$

平衡常数有两种，分别对应两种测量方式：

**$K_c$**
:   用**浓度**（$[\ ]$）表示的平衡常数。

**$K_p$**
:   用**压强**（$(P)$）表示的平衡常数。

从定量角度看，可以通过计算 $K_c$ 或 $K_p$ 来判断反应是否正在达到平衡。

对于给定的反应，在给定温度下，$K_c$ 或 $K_p$ 是常数。
{.star}

关于每一个 $K_c$ 和 $K_p$，要记住两点：

- $K_c$ 和 $K_p$ **没有单位**。其中每一项都是活度，而活度是一个比值，单位已经约掉了。
- 对于给定的反应，$K_c$ 和 $K_p$ **只有在温度改变时**才会改变。改变浓度、压强或体积会使反应发生移动
  （见[勒夏特列原理](le-chatelier.md)），但最终会回到同一个 K。

## 如何计算 Kc 或 Kp {#how-to-calculate-kc-or-kp}

以一个所有物质都是气体的一般反应为例：$aJ_{(g)} + bK_{(g)} \rightleftharpoons cL_{(g)} + dM_{(g)}$。
平衡常数等于**产物比反应物**，每一项都以其化学计量系数为指数。

!!! formula "平衡常数 Kc"
    $$\underset{[\ ]}{K_c} = \frac{[L]^c\cdot[M]^d}{[J]^a\cdot[K]^b}$$

    适用于 $aJ + bK \rightleftharpoons cL + dM$

!!! formula "平衡常数 Kp"
    $$\underset{(P)}{K_p} = \frac{(P_L)^c\cdot(P_M)^d}{(P_J)^a\cdot(P_K)^b}$$

    适用于 $aJ_{(g)} + bK_{(g)} \rightleftharpoons cL_{(g)} + dM_{(g)}$

### 固体和液体不写入表达式 {#solids-and-liquids-are-left-out}

在 $K_c$ 或 $K_p$ 的表达式中，**固体和液体**<span class="boxed">不</span>写入，因为它们的活度 $= 1$。

固体不参与反应！
{.star}

!!! example "例题：方程式中有固体"
    $$\ce{P4(s) + 5O2(g) <=> P4O10(s)}$$

    $\ce{P4}$ 和 $\ce{P4O10}$ 都是固体，所以都记作 1，只剩下 $\ce{O2}$：

    $$K_c = \frac{1}{1\cdot[\ce{O2}]^5} = \frac{1}{[\ce{O2}]^5}$$

    $$K_p = \frac{1}{(P_{\ce{O2}})^5}$$

凡是适用于 $K_p$ 的规则，也都适用于 $K_c$。
{.star}

### 练习写 K 的表达式 {#practice-writing-k-expressions}

同样的三条规则适用于每个反应：产物比反应物，系数变成指数，固体和液体不写入。

!!! example "例题：系数变成指数"
    $$\ce{N2O4(g) <=> 2NO2(g)}$$

    $\ce{NO2}$ 前的系数 2 变成指数 2：

    $$K_c = \frac{[\ce{NO2}]^2}{[\ce{N2O4}]} \qquad K_p = \frac{(P_{\ce{NO2}})^2}{(P_{\ce{N2O4}})}$$

!!! example "例题：固体分解生成气体"
    $$\ce{CaCO3(s) <=> CaO(s) + CO2(g)}$$

    两种固体的活度都 $= 1$，所以只剩下气体：

    $$K_c = \frac{1\cdot[\ce{CO2}]}{1} = [\ce{CO2}] \qquad K_p = P_{\ce{CO2}}$$

!!! example "例题：有液态水参与的水溶液反应"
    $$\ce{NH3(aq) + H2O(l) <=> NH4+(aq) + OH-(aq)}$$

    $\ce{H2O(l)}$ 是纯液体，所以不写入。反应中没有气体，所以只写 $K_c$：

    $$K_c = \frac{[\ce{NH4+}]\cdot[\ce{OH-}]}{[\ce{NH3}]}$$

只有**气体**写入 $K_p$；溶解的 $(aq)$ 物质以浓度的形式写入 $K_c$。
{.star}

## K 的大小说明了什么 {#what-the-size-of-k-tells-you}

K 是产物比反应物，所以它的大小表明平衡混合物偏向哪一边。

| K 的大小 | 这个分数… | 平衡时主要是… |
|---|---|---|
| $K \gg 1$（例如 $3.1\cdot10^{14}$） | 分子大 | **产物**（有利于产物） |
| $K \approx 1$ | 大致相当 | 反应物和产物的量相近 |
| $K \ll 1$（例如 $2.145\cdot10^{-5}$） | 分母大 | **反应物**（有利于反应物） |

这两个示例数值都来自本笔记：$3.1\cdot10^{14}$ 是通过[将基元步骤相加](manipulating-k.md)求出的 $K_p$，
$2.145\cdot10^{-5}$ 是 [PCl₅ RICE 表](rice-tables.md)求出的 $K_c$。
