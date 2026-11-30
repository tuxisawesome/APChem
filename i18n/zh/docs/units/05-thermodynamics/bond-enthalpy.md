---
title: 键焓
unit: 5
description: 求 ΔH°RXN 的第三种方法——把反应物中断裂的化学键的键焓 (H°b) 相加，再减去生成物中形成的化学键的键焓——附 C₂H₄ 燃烧的例题。
sources:
  - {nb: "1", pages: "93"}
  - {nb: "class-notes", pages: "97, 99"}
dates: ["11/13/26"]
tags: [bond enthalpy, enthalpy, ΔH, bonds, Lewis structures, combustion]
source_hash: faa5ab097847
---

!!! objective "学生能够"
    - 运用键焓的概念求出 $\Delta H_{RXN}$。

## 键焓 (Hb) {#bond-enthalpy-hb}

断开任何一个化学键都需要能量。每一种键所需的能量就是它的键焓。

**键焓 (bond enthalpy)** ($H_b$)
:   在气相中断开一摩尔某种特定化学键（例如 C–H）所需的能量，单位为 $\frac{kJ}{mol}$。断键总是需要能量，
    所以键焓总是正值。

要使用键焓，先根据每个分子的路易斯结构 (Lewis structure) 数出化学键。甲烷 $\ce{CH4}$ 有
**4 个 C–H 键**：

```lewis
items:
  - id: ch4
    molecule:
      atoms:
        C: {at: [0, 0]}
        H1: {at: [0, -1]}
        H2: {at: [1, 0]}
        H3: {at: [0, 1]}
        H4: {at: [-1, 0]}
      bonds: [[C, H1], [C, H2], [C, H3], [C, H4]]
    label: "CH4：4 个 C–H 键"
  - text: "        "
  - id: o2
    molecule:
      atoms:
        O1: {at: [0, 0], lone: [n, w]}
        O2: {at: [1, 0], lone: [n, e]}
      bonds: [[O1, O2, 2]]
    label: "O2：1 个 O=O（双）键"
caption: 数出每个路易斯结构中的化学键
```

## 键的强度与键长 {#bond-strength-and-length}

两个原子之间的键越多，键就越强、越短，键焓也就越大：

| 键 | 键焓 | 强度 | 键长 |
|---|:-:|---|---|
| 三键 ($\equiv$) | 最高 | 最强 | 最短 |
| 双键 ($=$) | 居中 | | |
| 单键 ($-$) | 最低 | 最弱 | 最长 |

$$\underbrace{\equiv}_{\text{强、短}}\ >\ =\ >\ \underbrace{-}_{\text{弱、长}}$$

## 由键焓求 ΔH°RXN {#hrxn-from-bond-enthalpies}

**反应的键焓 (bond enthalpy of a RXN)** ($\Delta H^{\circ}_{b}$) 等于反应物键焓之和减去生成物键焓之和：

!!! formula "反应的键焓 (ΔH°b)"
    $$\underset{RXN}{\Delta} H^{\circ}_{b} = \Sigma H^{\circ}_{b}\ \text{反应物} - \Sigma H^{\circ}_{b}\ \text{生成物}$$

    每个 $H^{\circ}_b$ 都要乘以该种键的摩尔数（系数乘以一个分子中这种键的数目）。

!!! note "反应物 − 生成物：与 ΔH°f 的顺序相反"
    反应物的键被**断开**，需要吸收能量 ($+$)。生成物的键被**形成**，会释放能量 ($-$)。所以这个公式是
    **反应物 − 生成物**，与[生成焓公式](enthalpy.md#method-2-standard-enthalpy-of-formation)
    （生成物 − 反应物）的顺序正好相反。

**步骤**

1. 配平方程式。
2. 画出每个分子的路易斯结构。
3. 数出每种键的数目，再乘以系数。
4. 把每个数目（以 mol 计）乘以对应的键焓，分别把反应物和生成物加起来。
5. $\Delta H^{\circ}_{b}$ = 反应物 − 生成物。

键焓是许多分子的平均值，所以用它算出的 $\Delta H$ 是一个相当接近的估计值。

!!! example "例题：C₂H₄ 的燃烧"
    计算下面反应的 $\Delta H^{\circ}_{b}$：

    $$\ce{C2H4(g) + 3O2(g) -> 2CO2(g) + 2H2O(g)}$$

    **画出化学键**，数出每种键并乘以系数：

    ```lewis
    items:
      - id: c2h4
        molecule:
          atoms:
            C1: {at: [0, 0]}
            C2: {at: [1, 0]}
            H1: {at: [-0.7, -0.7]}
            H2: {at: [-0.7, 0.7]}
            H3: {at: [1.7, -0.7]}
            H4: {at: [1.7, 0.7]}
          bonds: [[C1, C2, 2], [C1, H1], [C1, H2], [C2, H3], [C2, H4]]
        label: "4 C–H, 1 C=C"
      - op: "+"
      - text: "3"
      - id: o2
        molecule:
          atoms:
            O1: {at: [0, 0], lone: [n, w]}
            O2: {at: [1, 0], lone: [n, e]}
          bonds: [[O1, O2, 2]]
        label: "3 O=O"
      - op: "->"
      - text: "2"
      - id: co2
        molecule:
          atoms:
            O1: {at: [0, 0], lone: [n, w]}
            C: {at: [1, 0]}
            O2: {at: [2, 0], lone: [n, e]}
          bonds: [[O1, C, 2], [C, O2, 2]]
        label: "2 · 2 C=O"
      - op: "+"
      - text: "2"
      - id: h2o
        molecule:
          atoms:
            O: {at: [0, 0], lone: [nw, ne]}
            H1: {at: [-0.8, 0.6]}
            H2: {at: [0.8, 0.6]}
          bonds: [[O, H1], [O, H2]]
        label: "2 · 2 O–H"
    ```

    | 键的种类 | 反应物（断开） | 生成物（形成） |
    |---|---|---|
    | 数目 | 4 C–H, 1 C=C, 3 O=O | 4 C=O, 4 O–H |

    **反应物**（键焓数据由课堂给出）：

    $$\Sigma H^{\circ}_b\ \text{反应物} = 4\,mol \cdot \frac{413\,kJ}{mol} + 1\,mol \cdot \frac{602\,kJ}{mol} + 3\,mol \cdot \frac{498\,kJ}{mol} = 3748\,kJ$$

    **生成物：**

    $$\Sigma H^{\circ}_b\ \text{生成物} = 4\,mol \cdot \frac{732\,kJ}{mol} + 4\,mol \cdot \frac{463\,kJ}{mol} = 4780\,kJ$$

    **反应物 − 生成物：**

    $$\Delta H^{\circ}_{b} = (3748 - 4780)\,kJ$$

    $$\Delta H^{\circ}_{b} = -1032\ kJ/mol$$

    $\Delta H$ 为负，所以该燃烧反应是[放热的](thermochemistry-basics.md#endothermic-vs-exothermic)：
    形成生成物的键时释放的能量，比断开反应物的键所需的能量更多。
