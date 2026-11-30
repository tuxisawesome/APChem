---
title: K 的变换
unit: 3
description: 不同条件下的 Kc 或 Kp 表达式——将反应逆转、将反应乘以 n、Kp 与 Kc 之间的换算、将基元步骤相加——以及由摩尔分数求分压。
sources:
  - {nb: "1", pages: "38-39, 49"}
  - {nb: "class-notes", pages: "38-43"}
dates: ["9/22/26", "9/25/26"]
tags: [equilibrium, Kc, Kp, Hess's law, mole fraction]
source_hash: 1021600f0632
---

## 不同条件下的 Kc 或 Kp 表达式 {#kc-or-kp-equations-for-different-conditions}

改变反应的写法时，它的平衡常数 (equilibrium constant) 会以可预测的方式改变。情况 1–4 都以合成氨为例：
$\ce{N2(g) + 3H2(g) <=> 2NH3(g)}$。

| 情况 | 对反应做了什么 | K 怎样变化 |
|---|---|---|
| 1. 起始反应 | 什么都不做：$\ce{N2 + 3H2 <=> 2NH3}$ | $K_c$ |
| 2. 将反应逆转 | 把它倒过来：$\ce{2NH3 <=> N2 + 3H2}$ | $K_c(\text{REV}) = \dfrac{1}{K_c}$ |
| 3. 将反应乘以 'n' | $n\ce{N2} + 3n\ce{H2} \rightleftharpoons 2n\ce{NH3}$ | $K_c('n') = (K_c)^n$ |
| 4. 在 $K_p$ 与 $K_c$ 之间换算 | 用压强代替浓度 | $K_p = K_c(RT)^{\Delta n}$ |
| 5. 将基元步骤相加 | 把各步骤相加得到总反应 | 各 K **相乘** |

### 1. 起始反应 {#1-the-starting-reaction}

起始的 $K_c$ 按常规方法写：产物比反应物，每一项都以其系数为指数。

!!! formula "N₂ + 3H₂ ⇌ 2NH₃ 的 Kc"
    $$K_c = \frac{[\ce{NH3}]^2}{[\ce{N2}]\cdot[\ce{H2}]^3}$$

### 2. 将反应逆转 {#2-reverse-the-reaction}

把反应倒过来写成 $\ce{2NH3(g) <=> N2(g) + 3H2(g)}$，分数就上下颠倒，所以新的常数是原来常数的**倒数**。

!!! formula memorize "逆反应的 Kc"
    $$K_c(\text{REV}) = \frac{[\ce{N2}]\cdot[\ce{H2}]^3}{[\ce{NH3}]^2} = \frac{1}{K_c}$$

### 3. 将反应乘以 'n' {#3-if-the-reaction-is-multiplied-by-n}

把每个系数都乘以 $n$，得到 $n\ce{N2} + 3n\ce{H2} \rightleftharpoons 2n\ce{NH3}$。
每个指数都乘以 $n$，所以平衡常数变为原来的 **$n$ 次方**。

!!! formula memorize "反应 × n 后的 Kc"
    $$K_c('n') = \frac{[\ce{NH3}]^{2n}}{[\ce{N2}]^n\cdot[\ce{H2}]^{3n}} = \left(\frac{[\ce{NH3}]^2}{[\ce{N2}]\cdot[\ce{H2}]^3}\right)^n = (K_c)^n$$

$n$ 不一定是整数：把反应乘以 $\frac{1}{2}$，就是对 K 开平方。
{.star}

!!! example "例题：氨合成反应不同写法下的 K"
    在 300°C 时，$\ce{N2(g) + 3H2(g) <=> 2NH3(g)}$ 的 $K_c = 0.052$。这个反应的其他各种写法，
    其 K 都可以由这一个数求出：

    | 反应的写法 | 做了什么 | 新的 $K_c$ |
    |---|---|---|
    | $\ce{N2 + 3H2 <=> 2NH3}$ | 起始反应 | $0.052$ |
    | $\ce{2NH3 <=> N2 + 3H2}$ | 逆转 | $K_c(\text{REV}) = \dfrac{1}{0.052} = 19.2$ |
    | $\ce{2N2 + 6H2 <=> 4NH3}$ | 乘以 2 | $K_c('2') = (0.052)^2 = 2.7\cdot10^{-3}$ |
    | $\ce{1/2N2 + 3/2H2 <=> NH3}$ | 乘以 $\frac{1}{2}$ | $(0.052)^{1/2} = 0.228$ |
    | $\ce{NH3 <=> 1/2N2 + 3/2H2}$ | 逆转并乘以 $\frac{1}{2}$ | $\left(\dfrac{1}{0.052}\right)^{1/2} = 4.39$ |

### 4. Kp 与 Kc 的关系 {#4-relationship-between-kp-kc}

$K_p$ 用分压 (partial pressure)，$K_c$ 用浓度。侧栏中的气体定律把两者联系起来：每个压强都可以用
$[\ ]RT$ 代替。

<div class="cols sidebar" markdown>
<div markdown>

从 $\ce{N2(g) + 3H2(g) <=> 2NH3(g)}$ 的 $K_p$ 出发：

$$K_p = \frac{(P_{\ce{NH3}})^2}{(P_{\ce{N2}})\cdot(P_{\ce{H2}})^3}$$

把每个压强换成 $[\ ]RT$：

$$K_p = \frac{[\ce{NH3}]^2\cdot(RT)^2}{[\ce{N2}]\cdot(RT)\cdot[\ce{H2}]^3\cdot(RT)^3}$$

各浓度组成 $K_c$，剩下的是 $(RT)$ 项：

$$K_p = K_c\cdot(RT)^{2-(1+3)}$$

</div>
<div markdown>

!!! formula "气体定律"
    $$PV = nRT$$

    $$P = \frac{nRT}{V}$$

    $$P = [\ ]RT$$

</div>
</div>

指数总是等于（产物中气体的摩尔数）−（反应物中气体的摩尔数）：

!!! formula memorize "Kp 与 Kc 的关系"
    $$K_p = K_c(RT)^{\Delta n}$$

    $R = 0.08206\ \dfrac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}$，$T$ = 以开尔文为单位的温度
    （$T = 273.15 + {}^\circ\text{C}$）

!!! formula memorize "Δn"
    $$\Delta n = \Sigma n_{products} - \Sigma n_{reactants}$$

    （气体的摩尔数）=（气态产物的系数之和）−（气态反应物的系数之和）

如果 $\Delta n = 0$（两边气体的摩尔数相同），那么 $(RT)^0 = 1$，$K_p = K_c$。
{.star}

!!! example "例题：300°C 时氨合成反应的 Kp"
    $$\ce{N2(g) + 3H2(g) <=> 2NH3(g)} \qquad K_c = 0.052$$

    1. **求 Δn：** $\Delta n = 2 - (1 + 3) = -2$
    2. **把 T 换算成开尔文：** $T = 273.15 + 300 = 573.15\ \text{K}$
    3. **求 RT：** $RT = 0.08206\ \dfrac{\text{L}\cdot\text{atm}}{\text{mol}\cdot\text{K}}\cdot573.15\ \text{K} = 47.03\ \dfrac{\text{L}\cdot\text{atm}}{\text{mol}}$
    4. **代入**（K 没有单位，所以单位都约掉）：

    $$K_p = K_c(RT)^{\Delta n} = 0.052\cdot(47.03)^{-2} = \frac{0.052}{2212} = 2.35\cdot10^{-5}$$

    $\Delta n$ 为负，所以算出的 $K_p$ 比 $K_c$ 小。

### 5. 分基元步骤进行的反应（盖斯定律的应用） {#5-reaction-happening-in-elementary-steps-hesss-law-application}

如果总反应是分**基元步骤 (elementary steps)** 进行的，就可以像盖斯定律 (Hess's law) 那样用这些步骤拼出总反应：
先改写每个步骤使其与总反应相符，再把它们相加。

!!! example "例题：由两个步骤拼出总反应"
    **总反应**（标 ✓ 的物质是各步骤必须对上的物质）：

    $$\ce{C(s) + CO2(g)} + \overset{\checkmark}{\ce{2Cl2(g)}} \rightleftharpoons \overset{\checkmark}{\ce{2COCl2(g)}}$$

    **基元步骤：**

    | 步骤 | 基元反应 | $K_p$ |
    |---|---|---|
    | i. | $\ce{COCl2(g) <=> CO + Cl2}$ | $K_{p_i} = 8.8\cdot10^{-12}$ |
    | ii. | $\ce{C(s) + CO2(g) <=> 2CO}$ | $K_{p_{ii}} = 2.4\cdot10^{-8}$ |

    **总反应：** $K_p = ?$

    **对步骤 i 的操作：** 两个操作——倒过来并乘以 2——所以它的常数变为
    $K_{p_i,\text{new}} = \left(\dfrac{1}{K_{p_i}}\right)^2 = \left(\dfrac{1}{8.8\cdot10^{-12}}\right)^2$。

    $$\text{i.}\quad \boxed{\ce{2CO}} + \ce{2Cl2 <=> 2COCl2}$$

    **对步骤 ii 不做操作：**

    $$\text{ii.}\quad \ce{C(s) + CO2(g)} \rightleftharpoons \boxed{\ce{2CO}}$$

    方框中的 $\ce{2CO}$ 是**中间体 (intermediate)**：步骤相加时它必须消掉。

    **把 i + ii 相加。** 两边的 $\ce{2CO}$ 相互抵消：

    $$\text{总反应：}\quad \cancel{\ce{2CO}} + \ce{2Cl2 + C(s) + CO2(g)} \rightleftharpoons \cancel{\ce{2CO}} + \ce{2COCl2}$$

    $$\ce{C(s) + CO2(g) + 2Cl2(g) <=> 2COCl2}$$

    把两个步骤的**常数相乘**，得到总反应的 $K_p$：

    $$K_{p,\text{overall}} = K_{p_i,\text{new}}\cdot K_{p_{ii}} = \left(\frac{1}{8.8\cdot10^{-12}}\right)^2\cdot2.4\cdot10^{-8}$$

    $$K_{p,\text{overall}} = (1.29\cdot10^{22})\cdot(2.4\cdot10^{-8}) = 3.1\cdot10^{14}$$

!!! formula "反应相加"
    反应相加时，$K_p$ 相乘：

    $$K_p = \left(\frac{1}{K_{p_i}}\right)^2\cdot K_{p_{ii}}$$

反应相加时，$K_p$ 相乘。
{.star}

### K 与 ΔH：同样的操作，不同的运算 {#k-vs-h-the-same-moves-different-math}

盖斯定律和平衡常数对反应做的是同样的操作（倒过来、乘以倍数、步骤相加），但 $\Delta H$ 是相加变化，
而 K 是相乘变化。

!!! formula "改写反应：K 与 ΔH"
    | 对反应做了什么 | $\Delta H$（盖斯定律） | $K$ |
    |---|---|---|
    | 逆转 | $-\Delta H$（热量项移到另一边） | $\dfrac{1}{K}$ |
    | 乘以 $n$ | $n\cdot\Delta H$ | $K^n$ |
    | 步骤相加 | $\Delta H_i + \Delta H_{ii}$ | $K_i\cdot K_{ii}$ |

## 摩尔分数 {#mole-fraction}

**摩尔分数 (mole fraction)** 表示混合物的总摩尔数中有多大比例属于某一组分。

!!! formula "摩尔分数"
    $$\text{摩尔分数} = \frac{\text{组分的 mol}}{\text{总摩尔数}}$$

在气体混合物中，每种气体占总摩尔数的比例，也就是它占总压强的比例
（[道尔顿分压定律 (Dalton's law)](../01-foundations-1/ideal-gas-equations.md#daltons-law-of-partial-pressures)）。
这就是用摩尔分数求出写入 $K_p$ 的分压的方法。

!!! formula "由摩尔分数求分压"
    $$P_A = (\text{摩尔分数})_A\cdot P_{total}$$

!!! example "例题：由摩尔分数求 Kp"
    反应 $\ce{N2O4(g) <=> 2NO2(g)}$ 的一个平衡混合物含有 0.60 mol $\ce{N2O4}$ 和
    0.40 mol $\ce{NO2}$，总压强为 2.0 atm。求 $K_p$。

    1. **总摩尔数：** $0.60\ \text{mol} + 0.40\ \text{mol} = 1.00\ \text{mol}$
    2. **摩尔分数：** $\ce{N2O4}$：$\dfrac{0.60\ \text{mol}}{1.00\ \text{mol}} = 0.60$；
       $\ce{NO2}$：$\dfrac{0.40\ \text{mol}}{1.00\ \text{mol}} = 0.40$
    3. **分压：** $P_{\ce{N2O4}} = 0.60\cdot2.0\ \text{atm} = 1.2\ \text{atm}$；
       $P_{\ce{NO2}} = 0.40\cdot2.0\ \text{atm} = 0.80\ \text{atm}$
    4. **Kp：**

    $$K_p = \frac{(P_{\ce{NO2}})^2}{(P_{\ce{N2O4}})} = \frac{(0.80)^2}{1.2} = 0.53$$

$K_p = K_c(RT)^{\Delta n}$
{.star}
