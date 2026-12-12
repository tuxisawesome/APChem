---
title: Standard Reduction Potentials
unit: 6
description: Calculating the cell potential E°cell from standard reduction potentials (two methods), oxidizing and reducing agents, oxidizing power, and the standard hydrogen electrode (E° = 0.00 V).
sources:
  - {nb: "1", pages: "100, 104-106"}
  - {nb: "class-notes", pages: "116"}
dates: ["12/9/26"]
tags: [electrochemistry, standard reduction potential, cell potential, oxidizing agent, reducing agent, standard hydrogen electrode]
---

## What a reduction potential means

A **standard reduction potential** ($E^{\circ}$) measures how strongly a substance *wants electrons*.
A large positive value means it grabs electrons easily (it is easily reduced); a large negative value
means it would much rather give electrons away.

**Standard reduction potential** ($E^{\circ}$)
:   The voltage of a half-reaction written as a reduction, measured under standard conditions
    (1 M, 1 atm, 25 °C) against the standard hydrogen electrode ($E^{\circ} = 0.00\ V$).

## The standard hydrogen electrode

A voltage is always a *difference* between two points, so a single half-reaction can't be measured
on its own. Chemists picked one half-reaction as the zero and measured everything else against it:

!!! formula "Standard hydrogen electrode (SHE)"
    $$\ce{2H+ + 2e- -> H2(g)} \qquad E^{\circ} = 0.00\ V$$

    1 M $\ce{H+}$ (from a strong acid such as $\ce{H2SO4}$), $\ce{H2}$ gas at 1 atm, on a platinum
    electrode.

```apparatus
parts:
  - type: beaker
    id: she
    style: cup
    fill: 0.6
    liquid: clear
    particles: [{text: "H^{+}", n: 4}, {text: "SO4^{2-}", n: 2, color: 2}]
labels:
  - {text: "2H^{+} + 2e^{-} → H2(g)", to: she.surface, side: right}
  - {text: "1 M strong acid (H2SO4)", to: she.liquid, side: right}
caption: "The hydrogen half-cell is the zero point: E° = 0.00 V"
```

**Standard hydrogen electrode** (SHE)
:   The reference half-cell, $\ce{2H+ + 2e- -> H2(g)}$ with 1 M $\ce{H+}$ and 1 atm $\ce{H2}$, whose
    reduction potential is defined as exactly $0.00\ V$; every other standard reduction potential is
    measured against it.

So a positive $E^{\circ}$ means "better at taking electrons than $\ce{H+}$", and a negative $E^{\circ}$
means "worse than $\ce{H+}$".

## Standard reduction potential table

Every half-reaction in the table is written as a reduction. These are the ones used in this unit,
from the strongest electron-grabber at the top to the weakest at the bottom:

| Half-reaction (reduction) | $E^{\circ}$ (V) | |
|---|:-:|---|
| $\ce{Cl2(g) + 2e- -> 2Cl^-}$ | $+1.36$ | ↑ easier to reduce |
| $\ce{Br2(l) + 2e- -> 2Br^-}$ | $+1.07$ | |
| $\ce{Ag+ + e- -> Ag(s)}$ | $+0.80$ | |
| $\ce{O2(g) + 2H2O + 4e- -> 4OH^-}$ | $+0.40$ | |
| $\ce{Cu^2+ + 2e- -> Cu(s)}$ | $+0.34$ | |
| $\ce{2H+ + 2e- -> H2(g)}$ | $0.00$ | the reference |
| $\ce{Fe^2+ + 2e- -> Fe(s)}$ | $-0.44$ | |
| $\ce{Zn^2+ + 2e- -> Zn(s)}$ | $-0.76$ | |
| $\ce{2H2O + 2e- -> H2(g) + 2OH^-}$ | $-0.83$ | |
| $\ce{Na+ + e- -> Na(s)}$ | $-2.71$ | ↓ easier to oxidize (the metal) |

To use a row as an oxidation, read it backwards and flip the sign: $\ce{Zn -> Zn^2+ + 2e-}$ has an
**oxidation potential** of $+0.76\ V$. {.star}

## Calculating the cell potential

In a cell, the half-reaction with the **higher** reduction potential wins the electrons and becomes
the cathode; the other one is forced to run backwards as the anode. There are two equivalent ways to
get $E^{\circ}_{cell}$, depending on which numbers you are holding:

| | Method 1 | Method 2 |
|---|---|---|
| Use when you have… | two **reduction** potentials | a reduction potential for the cathode and an **oxidation** potential for the anode |
| Formula | $E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode}$ | $E^{\circ}_{cell} = E^{\circ}_{cathode} + E^{\circ}_{anode}$ |

!!! formula memorize "Cell potential (reduction potentials)"
    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode}$$

    $E^{\circ}_{cathode}$ and $E^{\circ}_{anode}$ are both **reduction** potentials, straight from the
    table.

!!! formula "Cell potential (oxidation potential for the anode)"
    $$E^{\circ}_{cell} = E^{\circ}_{cathode} + E^{\circ}_{anode}$$

    $E^{\circ}_{cathode}$ is a **reduction** potential; $E^{\circ}_{anode}$ is the anode's
    **oxidation** potential (its reduction potential with the sign flipped).

The subtraction in Method 1 *is* the sign flip in Method 2 — they always agree. {.star}

!!! example "Example: the Zn/Cu cell, both ways"
    Reduction potentials: $\ce{Cu^2+/Cu} = +0.34\ V$, $\ce{Zn^2+/Zn} = -0.76\ V$. Cu has the higher
    value, so Cu is the cathode and Zn is the anode.

    | Method 1 | Method 2 |
    |---|---|
    | $E^{\circ}_{cell} = \underbrace{0.34\ V}_{(Cu)} - \underbrace{(-0.76\ V)}_{(Zn)}$ | $E^{\circ}_{cell} = \underbrace{0.34\ V}_{(Cu)} + \underbrace{0.76\ V}_{(Zn,\ \text{ox})}$ |
    | $E^{\circ}_{cell} = +1.10\ V$ | $E^{\circ}_{cell} = +1.10\ V$ |

    ∴ $E^{\circ}_{cell} > 0$: spontaneous, a galvanic cell.

| $E^{\circ}_{cell}$ | The reaction is… | Cell |
|:-:|---|---|
| $> 0$ (positive) | spontaneous | [galvanic (voltaic)](galvanic-cells.md#two-types-of-electrochemical-cells) |
| $< 0$ (negative) | non-spontaneous (forced) | [electrolytic](electrolysis.md) |

## Oxidizing and reducing agents

The names sound backwards at first: each agent is named for what it does *to the other substance*.

!!! example "Example: Fe + 2Ag⁺"
    $$\ce{Fe + 2Ag+ -> 2Ag(s) + Fe^2+}$$

    | | $\ce{Fe -> Fe^2+ + 2e-}$ | $\ce{Ag+ + e- -> Ag}$ |
    |---|---|---|
    | Happens to it | oxidized (anode) | reduced (cathode) |
    | What it does to the other | gives $\ce{Ag+}$ the electrons it needs to be reduced | takes Fe's electrons, so Fe is oxidized |
    | Name | **reducing agent** | **oxidizing agent** |
    | $E^{\circ}$ (reduction) | $-0.44\ V$ | $+0.80\ V$ |

    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = 0.80\ V - (-0.44\ V) = +1.24\ V$$

The balanced equation needs $\ce{2Ag+}$, but the silver potential stays $+0.80\ V$: **never multiply
$E^{\circ}$ by a coefficient.** A potential is like a temperature — doubling the amount doesn't
double it. {.star}

See also [Oxidizing & reducing agents](../02-foundations-2/oxidation-numbers.md#oxidizing-reducing-agents).

## Oxidizing power

A substance's position in the table tells you how strong an agent it is.

| Where in the table | Left side (gains e⁻) is a… | Right side (loses e⁻) is a… |
|---|---|---|
| top: very positive $E^{\circ}$ | strong oxidizing agent ($\ce{Cl2}$, $\ce{Br2}$) | weak reducing agent ($\ce{Cl^-}$) |
| bottom: very negative $E^{\circ}$ | weak oxidizing agent ($\ce{Na+}$, $\ce{Zn^2+}$) | strong reducing agent (Na, Zn) |

The two powers trade off: the better a substance is at taking electrons, the worse its partner is at
giving them back.

!!! example "Example: Cl₂ vs Br₂"
    $\ce{Cl2}$: $+1.36\ V$; $\ce{Br2}$: $+1.07\ V$.

    - $\ce{Cl2}$ has the more positive potential → it is the **stronger oxidizing agent**.
    - $\ce{Br2}$ is the weaker oxidizing agent, so its partner $\ce{Br^-}$ is the better reducing agent
      of the two ions.
    - ∴ $\ce{Cl2}$ can oxidize $\ce{Br^-}$: $\ce{Cl2 + 2Br^- -> 2Cl^- + Br2}$, $E^{\circ}_{cell} = 1.36\ V - 1.07\ V = +0.29\ V$.

Patterns worth noticing:

- **Electronegative elements** (the halogens, far right of the periodic table) pull electrons hard:
  very positive $E^{\circ}$, strong oxidizing agents.
- **Group 1A metals** give electrons away easily: very negative $E^{\circ}$, the strongest reducing
  agents in the table and the opposite of the halogens.
