---
title: Concentration Cells
unit: 6
description: A concentration cell has the same half-reaction on both sides with different concentrations — which side is the anode, why E° = 0 but the cell still runs, using the Nernst equation, and when it stops.
sources:
  - {nb: "1", pages: "118"}
dates: ["12/14/26"]
tags: [electrochemistry, concentration cell, galvanic cell, Nernst equation, non-standard conditions]
---

## Same solution, different concentrations

A **concentration cell** is a galvanic cell where both half-cells are the *same* metal in the *same*
solution — only the concentrations differ. For example, copper electrodes in $0.1M$ and $1M$
$\ce{CuSO4}$.

**Concentration cell**
:   A galvanic cell whose two half-cells contain the same electrode and the same ions at different
    concentrations; it runs until the two concentrations are equal.

Both sides have the same half-reaction, so

$$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = 0.34\ V - 0.34\ V = 0\ V$$

But the cell still produces a voltage, because it is **not** at standard conditions: the two
concentrations are not both $1M$. The voltage comes entirely from the difference in concentration. {.star}

## Which side is which

Nature tries to even out the concentrations, so the reaction runs to make the dilute side more
concentrated and the concentrated side more dilute.

| | Dilute side ($0.1M$) | Concentrated side ($1M$) |
|---|---|---|
| Electrode | **anode** (oxidation) | **cathode** (reduction) |
| Half-reaction | $\ce{Cu(s) -> Cu^2+ + 2e-}$ | $\ce{Cu^2+ + 2e- -> Cu(s)}$ |
| $[\ce{Cu^2+}]$ | increases (more $\ce{Cu^2+}$ ions are made) | decreases |
| Electrode mass | decreases | increases (copper deposited) |

```apparatus
parts:
  - type: galvanic-cell
    left: "Cu (anode)"
    right: "Cu (cathode)"
    left_liquid: clear
    left_particles: [{text: "Cu^{2+}", n: 2}]
    right_particles: [{text: "Cu^{2+}", n: 7}]
labels:
  - {text: Salt bridge, to: galvanic-cell.bridge, side: right}
  - {text: "0.1 M CuSO4", to: galvanic-cell.left_liquid, side: bottom, offset: [50, 0]}
  - {text: "1 M CuSO4", to: galvanic-cell.right_liquid, side: bottom, offset: [-50, 0]}
caption: "Concentration cell: electrons flow from the dilute side to the concentrated side"
```

The electrons flow through the wire from the dilute side to the concentrated side, and the salt
bridge balances the charge as usual. {.star}

## Cell potential from the Nernst equation

Since $E^{\circ}_{cell} = 0$, the [Nernst equation](free-energy-cell-potential.md#nernst-equation)
gives the whole voltage. The overall reaction just moves $\ce{Cu^2+}$ from the concentrated side to
the dilute side:

$$\ce{Cu^2+}(1M,\ \text{cathode}) \ce{->} \ce{Cu^2+}(0.1M,\ \text{anode}) \qquad Q = \frac{[\ce{Cu^2+}]_{anode}}{[\ce{Cu^2+}]_{cathode}}$$

!!! formula "Concentration cell potential (298 K)"
    $$E_{cell} = 0 - \frac{0.0592\ V}{n}\cdot\log\left(\frac{[\ ]_{dilute}}{[\ ]_{concentrated}}\right)$$

    $E^{\circ}_{cell} = 0$; $n$ = mol e⁻ in the half-reaction. The ratio is less than 1, so the log is
    negative and $E_{cell}$ is positive.

!!! example "Example: Cu in 0.1 M and 1 M CuSO₄"
    $n = 2$ ($\ce{Cu^2+ + 2e- -> Cu}$), $[\ ]_{dilute} = 0.1M$, $[\ ]_{concentrated} = 1M$.

    $$
    \begin{aligned}
    E_{cell} &= 0 - \frac{0.0592\ V}{2}\cdot\log\left(\frac{0.1\ \cancel{M}}{1\ \cancel{M}}\right) \\
    &= -(0.0296\ V)\cdot(-1) \\
    &= \boxed{+0.0296\ V}
    \end{aligned}
    $$

    ∴ Positive: spontaneous, but a much smaller voltage than a cell made of two different metals.

## When does it stop?

As the cell runs, the dilute side gets more concentrated and the concentrated side gets more dilute.
The cell operates until $[\ce{Cu^2+}]$ is equal on both sides: then $Q = 1$, $\log(Q) = 0$ and
$E_{cell} = 0$. The battery is dead.

## Concentration cells in biology

Living cells use the same idea. Nerve cells keep different concentrations of ions (such as
$\ce{Na+}$ and $\ce{K+}$) inside and outside the cell membrane, and that concentration difference
creates the small voltage that carries nerve signals.
