---
title: 学习方法
description: 如何处理 FRQ、小测验的形式，以及课堂上的学习习惯。
sources:
  - {nb: "1", pages: "23, 49, 67, 77-78"}
source_hash: e4258deefe7a
---

课堂上学到的、适用于每个单元的技巧和常规做法。

## 如何处理 FRQ {#how-to-process-an-frq}

做自由作答题 (free-response question, FRQ) 时，先把题目**解码 (decode)** 再开始计算，会容易很多。
先准备好一张草稿纸，然后按三个步骤来做。

1. **把草稿纸折起来**，让**右侧**形成一个窄栏，并在这一栏的顶部（折痕处）写上
   **"Decode FRQ"**——这就是*解码栏 (decode column)*。
2. **检查方程式是否已配平。** 如果没有，先把它配平。
3. **解码题目：** 在求解之前，把每个已知量（连同单位）都写进这一栏。
   在左边空着的地方演算。

```apparatus
parts:
  - {type: scrap-paper, id: p, width: 220, height: 230}
labels:
  - {text: "折痕 (fold)", to: p.fold, side: top}
  - {text: "已知量 + 单位", to: p.column, side: right, arrow: true}
  - {text: "演算区", to: p.paper, side: left, arrow: true}
caption: '把右侧折成一栏，并在顶部写上 "Decode FRQ"'
```

几乎每道化学平衡 FRQ 都会用到的两样东西：

- **摩尔分数 (mole fraction)** $= \dfrac{\text{该组分的摩尔数}}{\text{总摩尔数}}$
- $K_p = K_c(RT)^{\Delta n}$——见[处理 K](units/03-equilibrium/manipulating-k.md)

## 哪些地方会扣分 {#what-costs-points}

--8<-- "grading-rules.md"

"Throwing one sentence on a FRQ will not be graded."（在 FRQ 上随手写一句话是不会给分的。）每次都要写出完整的结构——
具体是什么样子，见[计算 pH](units/04-acid-base/calculating-ph.md)。 {.star}

## 始终使用量纲分析 {#always-use-dimensional-analysis}

**AP 考试要求使用量纲分析 (dimensional analysis)！** 写出每一个换算因子及其单位，
让单位逐步约掉，最后得到答案。 {.star}

## 小测验形式 {#quiz-format}

| 部分 | 题目 | 时间 |
|---|---|---|
| 选择题 (multiple choice) | 25 道 MCQ（会逐渐增加到 35 道） | 45 分钟 |
| 自由作答题 (free response) | 3 道 FRQ，从练习单的 FRQ 题库中选出 | 45 分钟 |

## 课堂常规 {#class-routines}

- **作业都列在追踪文档 (tracking document) 上**——每天都要照着它做。
- **每天复习**，而不只是在考试之前。
- **积极主动**——有问题尽早求助（答疑时间：午饭的前 20 分钟，247 教室）。

## 实验报告格式 {#lab-report-format}

每次做实验，都要按照以下格式写报告：

1. **实验目的 (Purpose)**
2. **使用的化学品 (Chemicals used)**
3. **实验室安全 (Safety in the lab)**——着装和化学品
4. **实验步骤 (Procedure)**——用 "we"（我们）作主语，用过去时
5. **计算 (Calculations)**
6. **结论 (Conclusions)**
7. **实验前问题 (Pre-lab questions)**——写在另一张纸上
8. **实验后问题 (Post-lab questions)**——写在另一张纸上

## 记忆口诀 {#mnemonics}

| 口诀 | 用来记什么 | 出处 |
|---|---|---|
| *No Smoking Pot* | 多原子离子的电荷列：N (−1)、S (−2)、P (−3) | [离子的命名](units/01-foundations-1/naming-ions-oxyacids.md) |
| *No Cheating, Bullying, Intimidating Students* | 溶解度表 I：$\ce{NO3-}$、$\ce{CH3COO-}$、$\ce{Br-}$/$\ce{I-}$/$\ce{Cl-}$、$\ce{SO4^2-}$ | [溶解度规则](units/02-foundations-2/solubility-rules.md) |
| *Smoking Counterproductive Zero* | 溶解度表 II：$\ce{S^2-}$、$\ce{CO3^2-}$、$\ce{PO4^3-}$、$\ce{OH-}$ | [溶解度规则](units/02-foundations-2/solubility-rules.md) |
| *Lose e⁻ oxidize, gain e⁻ reduce*（失电子被氧化，得电子被还原） | 氧化还原 | [氧化数](units/02-foundations-2/oxidation-numbers.md) |

## 额外帮助 {#extra-help}

- **The Organic Chemistry Tutor**（YouTube）——化学计量的讲解视频很好；我写
  [化学计量](units/01-foundations-1/stoichiometry.md)笔记时就参考了它。
