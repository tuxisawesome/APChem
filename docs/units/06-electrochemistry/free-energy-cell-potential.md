---
title: Free Energy & Cell Potential
unit: 6
description: How ΔG°, K and E°cell are connected — ΔG° = −nFE°cell with Faraday's constant, the Nernst equation for non-standard conditions, and E°cell = (0.0592 V/n)·log K at equilibrium.
sources:
  - {nb: "1", pages: "114-115"}
dates: ["12/10/26"]
tags: [electrochemistry, Gibbs free energy, cell potential, Faraday's constant, Nernst equation, equilibrium constant, non-standard conditions]
---

## Cell potential and free energy

$E^{\circ}_{cell}$, $\Delta G^{\circ}$ and $K$ are three ways of answering the same question: *how much
does this reaction want to go forward?* A galvanic cell turns that "want" into electrical work by
pushing electrons through the wire, and the most work it can possibly do is the free energy change:

$$\Delta G^{\circ} = w_{max}$$

Electrical work is charge × voltage. Moving a charge $q$ through a potential difference
$E^{\circ}_{cell}$ does work $q\cdot E^{\circ}_{cell}$ on the surroundings, so the system's free energy
drops by that much — that is where the minus sign comes from.

| Quantity | Value |
|---|---|
| $q$ = charge of 1 e⁻ | $1.602\cdot10^{-19}\ \dfrac{C}{e^-}$ |
| charge of 1 mol e⁻ | $96485\ \dfrac{C}{mol\ e^-}$ = $F$, Faraday's constant |
| charge of $n$ mol e⁻ | $nF$ |

!!! formula memorize "Faraday's constant"
    $$F = 96485\ \frac{C}{mol\ e^-}$$

    The charge of 1 mol of electrons: $(6.022\cdot10^{23}\ e^-)\cdot(1.602\cdot10^{-19}\ \frac{C}{e^-})$.

**Faraday's constant** ($F$)
:   The charge of one mole of electrons, $96485\ \frac{C}{mol\ e^-}$.

!!! formula memorize "Free energy and cell potential"
    $$\Delta G^{\circ} = -nFE^{\circ}_{cell}$$

    $n$ = mol e⁻ transferred in the balanced redox reaction, $F = 96485\ \frac{C}{mol\ e^-}$,
    $E^{\circ}_{cell}$ in V ($1\ V = 1\ \frac{J}{C}$), so $\Delta G^{\circ}$ comes out in J.

Because of the minus sign, a positive $E^{\circ}_{cell}$ always means a negative $\Delta G^{\circ}$. {.star}

| $E^{\circ}_{cell}$ | $\Delta G^{\circ}$ | $K$ | The reaction… | Cell |
|:-:|:-:|:-:|---|---|
| $> 0$ | $< 0$ | $> 1$ | is spontaneous | [galvanic (voltaic)](galvanic-cells.md) |
| $< 0$ | $> 0$ | $< 1$ | is non-spontaneous | [electrolytic](electrolysis.md) |
| $= 0$ | $= 0$ | $= 1$ | is at equilibrium | |

!!! example "Example: ΔG° for the Zn/Cu cell"
    $\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$, $E^{\circ}_{cell} = +1.10\ V$; 2 e⁻ are transferred,
    so $n = 2\ mol\ e^-$.

    $$
    \begin{aligned}
    \Delta G^{\circ} &= -nFE^{\circ}_{cell} \\
    &= -(2\ mol\ e^-)\cdot\left(96485\ \frac{C}{mol\ e^-}\right)\cdot\left(1.10\ \frac{J}{C}\right) \\
    &= -212267\ J \\
    &= \boxed{-212\ kJ}
    \end{aligned}
    $$

    ∴ $\Delta G^{\circ} < 0$: spontaneous, as expected for a galvanic cell.

This connects to [Gibbs free energy](../05-thermodynamics/gibbs-free-energy.md#grxn-and-k), where
$\Delta G^{\circ}_{RXN} = -RT\cdot\ln(K)$.

## Nernst equation

The **Nernst equation** gives the cell potential under non-standard conditions
($P \neq 1\ atm$, $[\ ] \neq 1M$). It comes from the
[reaction isotherm](../05-thermodynamics/gibbs-free-energy.md#grxn-for-non-standard-conditions)
$\Delta G = \Delta G^{\circ} + RT\cdot\ln(Q)$, with $\Delta G = -nFE_{cell}$:

$$-nFE_{cell} = -nFE^{\circ}_{cell} + RT\cdot\ln(Q)$$

Divide every term by $-nF$:

!!! formula memorize "Nernst equation"
    $$E_{cell} = E^{\circ}_{cell} - \frac{RT\cdot\ln(Q)}{nF}$$

    $R = 8.314\ \frac{J}{mol\cdot K}$, $T = 298\ K$, $F = 96485\ \frac{C}{mol\ e^-}$, $n$ = mol e⁻
    transferred, $Q$ = the reaction quotient.

**Nernst equation**
:   The equation $E_{cell} = E^{\circ}_{cell} - \frac{RT\cdot\ln(Q)}{nF}$, which gives the cell potential
    under non-standard conditions (pressures not 1 atm, concentrations not 1 M).

At $T = 298\ K$, the constants combine with $\ln(Q) = 2.303\cdot\log(Q)$:

$$\frac{RT}{F}\cdot2.303 = \frac{\left(8.314\ \frac{J}{mol\cdot K}\right)\cdot(298\ K)}{96485\ \frac{C}{mol}}\cdot2.303 = 0.0592\ V$$

!!! formula "Nernst equation at 298 K"
    $$E_{cell} = E^{\circ}_{cell} - \frac{0.0592\ V\cdot\log(Q)}{n}$$

What the equation says, case by case:

| Conditions | $\log(Q)$ | $E_{cell}$ compared with $E^{\circ}_{cell}$ |
|---|:-:|---|
| standard ($Q = 1$) | $0$ | equal |
| lots of reactant, little product ($Q < 1$) | $< 0$ | larger: the cell pushes harder |
| lots of product, little reactant ($Q > 1$) | $> 0$ | smaller: the cell weakens |

As a battery runs, products build up and $Q$ rises, so its voltage slowly falls. {.star}

The units of $\frac{RT}{F}$ work out to volts:

$$\frac{RT}{F} = \frac{\frac{J}{\cancel{mol}\cdot\cancel{K}}\cdot\cancel{K}}{\frac{\text{coulombs}}{\cancel{mol}}} = \boxed{\frac{J}{\text{coulombs}} = V}$$

## At equilibrium

When the cell reaches equilibrium, it is a dead battery: $E_{cell} = 0$ and $Q = K$.

$$0 = E^{\circ}_{cell} - \frac{0.0592\ V\cdot\log(K)}{n}$$

!!! formula "E°cell and K at equilibrium"
    $$E^{\circ}_{cell} = \frac{0.0592\ V\cdot\log(K)}{n}$$

    At $298\ K$. Rearranged: $\log(K) = \dfrac{n\cdot E^{\circ}_{cell}}{0.0592\ V}$.

!!! example "Example: K for the Zn/Cu cell"
    $E^{\circ}_{cell} = +1.10\ V$, $n = 2$.

    $$
    \begin{aligned}
    \log(K) &= \frac{n\cdot E^{\circ}_{cell}}{0.0592\ V} = \frac{2\cdot(1.10\ \cancel{V})}{0.0592\ \cancel{V}} = 37.162 \\
    K &= 10^{37.162} = \boxed{1.45\cdot10^{37}}
    \end{aligned}
    $$

    ∴ $K \gg 1$: products are heavily favored, matching $E^{\circ}_{cell} > 0$ and $\Delta G^{\circ} < 0$.
