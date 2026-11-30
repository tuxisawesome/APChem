---
title: 酸与碱
unit: 4
description: 复习荣誉化学 (Honors Chemistry) 中学过的酸与碱——水合氢离子与氢离子的区别，以及需要背熟的强酸和强碱。
sources:
  - {nb: "1", pages: "53"}
dates: ["10/7/26"]
tags: [acids, bases, hydronium, hydrogen ion]
source_hash: 88171c4112d5
---

!!! objective "学生能够"
    复习荣誉化学 (Honors Chemistry) 中酸 (acid) 与碱 (base) 的基础知识。

!!! objective "语言目标"
    - 酸碱理论 (acid-base theories)
    - 共轭对 (conjugate pairs)
    - 酸或碱的强弱 (strength of an acid or a base)
    - 水合氢离子与氢离子 (hydronium vs. hydrogen ion)
    - 水 (water)

## 水合氢离子与氢离子 {#hydronium-ion-vs-hydrogen-ion}

**氢离子 (hydrogen ion)**（$\ce{H+}$）遇到水时，会与 $\ce{H2O}$ 中氧原子上的一对孤对电子成键，
变成 **水合氢离子 (hydronium ion)**（$\ce{H3O+}$）：

```lewis
items:
  - {text: "H+", label: "氢\n离子"}
  - op: "+"
  - molecule:
      atoms:
        O: {at: [0, 0], lone: [n, w]}
        H1: {at: [-0.8, 0.6]}
        H2: {at: [0.8, 0.6]}
      bonds: [[O, H1], [O, H2]]
    label: "(H2O)"
  - op: "=>"
  - molecule:
      bracket: true
      charge: "+"
      atoms:
        O: {at: [0, 0], lone: [n]}
        H1: {at: [-1, 0]}
        H2: {at: [-0.6, 0.8]}
        H3: {at: [0.6, 0.8]}
      bonds: [[O, H1], [O, H2], [O, H3]]
    label: "(H3O+)"
```

因为 **1 mol $\ce{H+}$ 能生成 1 mol $\ce{H3O+}$**，所以两者的量总是相等。

它们的浓度相同！ {.star}

!!! formula "水合氢离子浓度 = 氢离子浓度"
    $$[\ce{H+}] = [\ce{H3O+}]$$

## 强酸与强碱（必背） {#strong-acids-bases-memorize}

以下是需要背熟的强酸 (strong acids) 和强碱 (strong bases)：

--8<-- "strong-acids-bases.md"
