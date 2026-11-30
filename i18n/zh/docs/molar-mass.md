---
title: 摩尔质量计算器
description: 输入化学式，得到它的摩尔质量、各元素的分项计算和质量分数，再在克、摩尔和粒子数之间换算。
hide: [toc]
tags: [stoichiometry]
source_hash: e9cce472ad23
---

输入一个化学式：元素符号首字母大写，下标直接写数字，原子团用括号，结晶水合物用点号。
计算器使用的是 [AP 元素周期表](reference.md)上印的原子质量，所以得出的答案和考试时算出来的一致。

<!-- wiki:molar-mass -->

## 计算原理 {#how-it-works}

把每种元素的原子个数乘以它的原子质量，再把结果全部加起来。括号后面的下标要乘到括号里的每一项：
$\ce{Ca(NO3)2}$ 含有 1 个 Ca、2 个 N 和 6 个 O。结果下方的换算器遵循和笔记中相同的
[换算链 (conversion chain)](units/01-foundations-1/stoichiometry.md#conversion-chain)：
克 ⇄ 摩尔 ⇄ 粒子数，每一步都带着单位。
