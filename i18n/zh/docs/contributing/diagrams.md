---
title: 图表参考
description: 本 wiki 能画的每一种图表，以及生成它的完整代码。
source_hash: 86f75a9beb6c
---

图表写成小段的 **YAML 代码块**——构建时会把它们变成能跟随浅色/深色模式的图。下面每个例子都先给出
代码，再给出效果。复制、粘贴，然后改改数值即可。

!!! tip "图表中的文字"
    化学式会自动加下标：`H2O` → H₂O，`[N2O4]` → [N₂O₄]。
    用 `^` 表示上标/电荷，用 `_` 表示其他下标：`SO4^{2-}`、`NH4^+`、
    `q_rxn`、`10^{-12}`。在引号内用 `\n` 换行。

如果某个代码块有错误，页面上会显示一个红色的 **Diagram error**（图表错误）框，说明哪里出了问题
（构建检查也会失败），所以出错的内容不会被发布。

## `rice` — RICE 表 {#rice-rice-tables}

和我的笔记一样有两种样式：带格线的**网格**（grid）和**紧凑**列表（compact）。

````markdown
```rice
R: "1PCl5(g) <=> 1PCl3(g) + Cl2(g)"
I: [0.149M, 0.002175M, 0M]
C: [-xM, +xM, +xM]
E: [0.148M, 0.003175M, 0.001M]
labels:
  I: "Initial [ ] (M)(P)"
  C: "Change (x)"
  E: "Equilibrium [ ] (M)(P)"
note: "* Negative sign is for reacting/disappearing"
```
````

```rice
R: "1PCl5(g) <=> 1PCl3(g) + Cl2(g)"
I: [0.149M, 0.002175M, 0M]
C: [-xM, +xM, +xM]
E: [0.148M, 0.003175M, 0.001M]
labels:
  I: "Initial [ ] (M)(P)"
  C: "Change (x)"
  E: "Equilibrium [ ] (M)(P)"
note: "* Negative sign is for reacting/disappearing"
```

````markdown
```rice
style: compact
R: "N2 + 3H2 <=> 2NH3"
I: [1.0M, 3.0M, 0M]
C: [-x, -3x, +2x]
E: ["$1.0 - x$", "$3.0 - 3x$", "$2x$"]
```
````

```rice
style: compact
R: "N2 + 3H2 <=> 2NH3"
I: [1.0M, 3.0M, 0M]
C: [-x, -3x, +2x]
E: ["$1.0 - x$", "$3.0 - 3x$", "$2x$"]
```

## `graph` — 示意图 {#graph-sketch-graphs}

曲线会平滑地穿过你给出的点。坐标可以用任何你喜欢的单位。

````markdown
```graph
x: {label: t}
y: {label: Concentration, min: 0, max: 1}
curves:
  - {points: [[0, .95], [1.5, .55], [4, .38], [10, .36]], label: "[N2O4]", label_at: start, color: 1}
  - {points: [[0, 0], [1.5, .45], [4, .6], [10, .62]], label: "[NO2]", label_at: start, color: 2}
annotations:
  - span: {x: 8.5, from: .36, to: .62}
    text: Equilibrium
caption: Concentration vs. time — the concentrations stop changing, but they are NOT equal.
```
````

```graph
x: {label: t}
y: {label: Concentration, min: 0, max: 1}
curves:
  - {points: [[0, .95], [1.5, .55], [4, .38], [10, .36]], label: "[N2O4]", label_at: start, color: 1}
  - {points: [[0, 0], [1.5, .45], [4, .6], [10, .62]], label: "[NO2]", label_at: start, color: 2}
annotations:
  - span: {x: 8.5, from: .36, to: .62}
    text: Equilibrium
caption: Concentration vs. time — the concentrations stop changing, but they are NOT equal.
```

其他标注：`callout`（带指示线的文字）、`arrow`、`text`、`hline` / `vline`
（虚线参考线）、`segment`、`point`。给坐标轴加上 `ticks: [0, 7, 14]` 就会显示刻度。

```graph
x: {label: t}
y: {label: Rate, min: 0, max: 1}
curves:
  - {points: [[0, .92], [2, .6], [5, .47], [10, .46]], label: "forward (N2O4)", label_at: start, color: 1}
  - {points: [[0, .04], [2, .3], [5, .44], [10, .46]], label: "reverse (NO2)", label_at: start, color: 2}
annotations:
  - callout: {at: [7.3, .8], to: [8, .47]}
    text: "equilibrium:\nrates are equal"
```

## `energy` — 反应能量图 {#energy-reaction-energy-diagrams}

````markdown
```energy
reactants: {E: 40, label: "N2 + 3H2"}
products: {E: 15, label: "2NH3"}
ts: {E: 80}
catalyst: {E: 60, label: catalyzed}
caption: An exothermic reaction (ΔH < 0).
```
````

```energy
reactants: {E: 40, label: "N2 + 3H2"}
products: {E: 15, label: "2NH3"}
ts: {E: 80}
catalyst: {E: 60, label: catalyzed}
caption: An exothermic reaction (ΔH < 0).
```

## `apparatus` — 带标注的实验仪器 {#apparatus-labeled-lab-equipment}

选择部件，设置液面高度（`fill`），再把标注指向有名字的位置（`anchor`，锚点）。
标注可以放在 `left`、`right`、`top` 或 `bottom`；加上 `arrow: true` 会画出箭头。

````markdown
```apparatus
parts:
  - {type: beaker, id: cup, style: cup, fill: 0.5, liquid: purple}
labels:
  - {text: Surroundings, to: cup.wall}
  - {text: "System\n(Reaction)", to: cup.liquid, arrow: true}
caption: System vs. surroundings
```
````

```apparatus
parts:
  - {type: beaker, id: cup, style: cup, fill: 0.5, liquid: purple}
labels:
  - {text: Surroundings, to: cup.wall}
  - {text: "System\n(Reaction)", to: cup.liquid, arrow: true}
caption: System vs. surroundings
```

<div class="cols" markdown>
<div markdown>

```apparatus
parts:
  - {type: coffee-cup, id: cc, fill: 0.55}
labels:
  - {text: Thermometer, to: cc.thermometer, side: right}
  - {text: Stirrer, to: cc.stirrer, side: left}
  - {text: "Styrofoam cups", to: cc.cup, side: right}
  - {text: "Solution (reaction)", to: cc.liquid, side: left, arrow: true}
caption: 咖啡杯量热计 (coffee-cup calorimeter)
```

</div>
<div markdown>

```apparatus
parts:
  - {type: bomb-calorimeter, id: b}
labels:
  - {text: Thermometer, to: b.thermometer, side: right}
  - {text: Stirrer, to: b.stirrer, side: left}
  - {text: Water, to: b.water, side: right}
  - {text: "Steel bomb", to: b.bomb, side: left}
  - {text: Sample, to: b.sample, side: right}
  - {text: Insulation, to: b.insulation, side: right}
caption: 弹式量热计 (bomb calorimeter)
```

</div>
</div>

<div class="cols" markdown>
<div markdown>

```apparatus
parts:
  - {type: titration, id: t, flask_liquid: clear}
labels:
  - {text: "Burette (NaOH)", to: t.burette, side: right}
  - {text: Stopcock, to: t.stopcock, side: right}
  - {text: "Acid + indicator", to: t.solution, side: right}
caption: 滴定装置
```

</div>
<div markdown>

```apparatus
parts:
  - {type: gas-collection, id: g}
labels:
  - {text: gas, to: g.gas, side: right, arrow: true}
  - {text: H2O, to: g.water, side: right}
  - {text: "Reaction", to: g.reaction, side: left}
caption: 排水集气法
```

</div>
</div>

全部部件：`beaker`（烧杯，样式 `beaker` / `cup`）、`test-tube`（试管）、`erlenmeyer`（锥形瓶）、
`volumetric-flask`（容量瓶）、`graduated-cylinder`（量筒）、`burette`（滴定管）、`titration`（滴定装置）、
`coffee-cup`（咖啡杯量热计）、`bomb-calorimeter`（弹式量热计）、`gas-collection`（集气装置）、
`scrap-paper`（草稿纸）、`rod`（金属棒）。液体颜色：`purple`、`blue`、`clear`、`pink`、`green`、
`amber`、`gray`。粒子示意图画在液体里面：

```apparatus
parts:
  - {type: beaker, id: b, fill: 0.7, liquid: clear, particles: [{text: "Na+", n: 4, color: 1}, {text: "Cl-", n: 4, color: 2}]}
  - {type: volumetric-flask, id: v, fill: 0.55, liquid: blue}
  - {type: graduated-cylinder, id: g, fill: 0.6, liquid: green}
  - {type: scrap-paper, id: p}
labels:
  - {text: "NaCl(aq)", to: b.wall, side: top}
  - {text: "calibration mark", to: v.mark, side: top}
  - {text: "fold → Decode FRQ column", to: p.fold, side: top}
```

金属棒 `rod`（加上 `hot: true` 会画出热波纹）可以立在容器里：给两个部件都设置 `at:` 位置，让它们重叠。

```apparatus
parts:
  - {type: beaker, id: bucket, style: cup, fill: 0.62, liquid: blue, at: [0, 0]}
  - {type: rod, id: rod, height: 150, hot: true, at: [6, -8]}
labels:
  - {text: "metal rod", to: rod.rod, side: left}
  - {text: "water", to: bucket.liquid, side: right}
```

`piston`（活塞）表示气体做功：活塞从 `start`（虚线）移动到 `end`（用气缸高度的比例表示），并画出箭头和
Δl 括线。让 `end` 低于 `start` 就表示压缩。

```apparatus
parts:
  - {type: piston, id: p, start: 0.3, end: 0.62}
labels:
  - {text: Surroundings, to: p.rod, side: right}
  - {text: "Final position", to: p.piston, side: left}
  - {text: "Initial position", to: p.initial, side: left}
  - {text: "System (gas)", to: p.gas, side: right}
```

`galvanic-cell`（原电池）画出用盐桥连接的两个半电池、各自的电极，以及带 e⁻ 流向箭头的导线
（`electrons: right | left | none`）。用 `left` 和 `right` 给电极命名；`power: true` 会加上电源，变成
双室电解池。`electrolytic-cell`（电解池）是一个容器、两个电极和一个电源。

```apparatus
parts:
  - type: galvanic-cell
    left: "Zn (anode)"
    right: "Cu (cathode)"
    left_particles: [{text: "Zn^{2+}", n: 2}]
    right_particles: [{text: "Cu^{2+}", n: 2}]
labels:
  - {text: Salt bridge, to: galvanic-cell.bridge, side: right}
```

```apparatus
parts:
  - {type: electrolytic-cell, left: "Anode", right: "Cathode"}
labels:
  - {text: Power supply, to: electrolytic-cell.power, side: right}
```

每个部件的完整锚点列表见 `wiki/diagrams/apparatus.py`。

## `lewis` — 路易斯结构与反应示意 {#lewis-lewis-structures-reaction-schemes}

原子放在网格上（1 = 一个键长；**y 向下增大**）。按方向添加孤对电子 (lone pairs)
（`n s e w ne nw se sw`），用 `circle:` 圈出一对电子，用 `bracket: true` 给离子加上方括号。

````markdown
```lewis
items:
  - id: nh3
    molecule:
      atoms:
        N: {at: [0, 0], lone: [n]}
        H1: {at: [-1, 0]}
        H2: {at: [-0.6, 0.8]}
        H3: {at: [0.6, 0.8]}
      bonds: [[N, H1], [N, H2], [N, H3]]
    brace: "Donates e⁻ pair: Base"
  - op: "+"
  - id: bh3
    molecule:
      atoms:
        B: {at: [0, 0]}
        Ha: {el: H, at: [0, -1]}
        Hb: {el: H, at: [1, 0]}
        Hc: {el: H, at: [0, 1]}
      bonds: [[B, Ha], [B, Hb], [B, Hc]]
    brace: "Accepts e⁻ pair: Acid"
arrows:
  - {from: nh3.N.lone.n, to: bh3.B, label: Docks, bend: -45}
```
````

```lewis
items:
  - id: nh3
    molecule:
      atoms:
        N: {at: [0, 0], lone: [n]}
        H1: {at: [-1, 0]}
        H2: {at: [-0.6, 0.8]}
        H3: {at: [0.6, 0.8]}
      bonds: [[N, H1], [N, H2], [N, H3]]
    brace: "Donates e⁻ pair: Base"
  - op: "+"
  - id: bh3
    molecule:
      atoms:
        B: {at: [0, 0]}
        Ha: {el: H, at: [0, -1]}
        Hb: {el: H, at: [1, 0]}
        Hc: {el: H, at: [0, 1]}
      bonds: [[B, Ha], [B, Hb], [B, Hc]]
    brace: "Accepts e⁻ pair: Acid"
arrows:
  - {from: nh3.N.lone.n, to: bh3.B, label: Docks, bend: -45}
```

运算符：`+`、`->`、`<=>`、`=>`（大空心箭头），可以选加 `above:` / `below:` 文字。
普通化学式用 `text:`。带方括号的离子：

```lewis
items:
  - {text: "H+", label: Hydrogen ion}
  - op: "+"
  - molecule:
      atoms:
        O: {at: [0, 0], lone: [n, w]}
        H1: {at: [0.8, 0.6]}
        H2: {at: [-0.8, 0.6]}
      bonds: [[O, H1], [O, H2]]
    label: "(H2O)"
  - op: "=>"
  - molecule:
      bracket: true
      charge: "+"
      atoms:
        O: {at: [0, 0], lone: [n]}
        H1: {at: [-1, 0]}
        H2: {at: [0.8, 0.6]}
        H3: {at: [-0.2, 1]}
      bonds: [[O, H1], [O, H2], [O, H3]]
    label: "(H3O+)"
```

双键/三键：`[C, O, 2]`。画成箭头的配位键 (coordinate bond)：`[N, B, dative]`。
多行：用 `rows: [[...items...], [...items...]]`。跨多个项目的大括号：
`braces: [{from: id1, to: id2, text: "Main acid/base"}]`。箭头可以用 `id.bottom` 从某个项目下方（其标签下面）
出发或结束，例如 `{from: hcl.bottom, to: nacl.bottom, bend: 44}`。

!!! warning "YAML 陷阱"
    在 YAML 里，`yes`、`no`、`on`、`off` 这类词会被读成 true/false——不要把它们用作 id
    （或者加上引号：`id: "no"`）。

## `phscale` — pH 标尺 {#phscale-the-ph-scale}

````markdown
```phscale
markers:
  - {pH: 2, label: "pH 2"}
  - {pH: 12, label: "pH 12"}
caption: Pins mark example pH values.
```
````

```phscale
markers:
  - {pH: 2, label: "pH 2"}
  - {pH: 12, label: "pH 12"}
caption: Pins mark example pH values.
```

设置 `strength: false` 可以隐藏 “weak → strong”（弱 → 强）箭头。

## `orbitals` — 电子排布 {#orbitals-electron-configuration}

用于[电子排布](../units/01-foundations-1/electron-configuration.md)的两种图：构造原理对角线图
（`chart: aufbau`，可选 `rows` 1–7 和 `stop`）和轨道方框图（`boxes:`，每个亚层一组，`e` 个电子按洪特规则放入）。

````markdown
```orbitals
chart: aufbau
stop: 3d
rows: 4
caption: The diagonal filling chart, highlighted up to 3d.
```
````

```orbitals
chart: aufbau
stop: 3d
rows: 4
caption: The diagonal filling chart, highlighted up to 3d.
```

````markdown
```orbitals
boxes:
  - {sub: 2p, e: 4}
  - {sub: 3d, e: 7}
  - {sub: 2p, e: 3, arrows: [ud, u, ""], wrong: true}
caption: Orbital boxes fill by Hund's rule.
```
````

```orbitals
boxes:
  - {sub: 2p, e: 4}
  - {sub: 3d, e: 7}
  - {sub: 2p, e: 3, arrows: [ud, u, ""], wrong: true}
caption: Orbital boxes fill by Hund's rule.
```

给某组方框设置 `arrows`（每个方框一个，取 `u`、`d`、`ud` 或 `""`）可以自己画，`wrong: true`
会把它打叉，`label` 可以改方框下面的文字。

## 其他视觉元素（不需要代码块） {#other-visuals-no-code-block-needed}

- **数学与方程：** `$\ce{N2 + 3H2 <=> 2NH3}$` → $\ce{N2 + 3H2 <=> 2NH3}$；
  `$K_c = \frac{[NH_3]^2}{[N_2][H_2]^3}$`。方框、删除线和标签也都可以用：
  `$\boxed{2CO}$`, `$\cancel{2CO}$`, `$\underbrace{\ce{HCl + NaOH}}_{\text{Main acid/base}}$`
  → $\underbrace{\ce{HCl + NaOH}}_{\text{Main acid/base}}$
- **流程图：** 用 ` ```mermaid ` 代码块。
- **分栏、T 型图、☆ 行、分隔线：** 见[样式指南](style-guide.md)。

## 添加新的图表类型 {#adding-a-new-diagram-type}

1. 新建 `wiki/diagrams/<kind>.py`，在里面写一个 `render(data: dict) -> str` 函数（可以复制 `rice.py`
   作为简单的例子；使用 `_svg.py` 里的辅助函数）。
2. 把它加到 `wiki/diagrams/__init__.py` 的 `KINDS` 里。构建时会自动把它识别为一种代码块。
3. 在本页添加一个例子。
