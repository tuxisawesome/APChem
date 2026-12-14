---
title: Electroplating
unit: 6
description: Electroplating with an electrolytic cell, and how much metal is deposited — current × time = charge, Faraday's constant, and the stoichiometry chain from seconds to grams.
sources:
  - {nb: "1", pages: "116-117"}
dates: ["12/14/26"]
tags: [electrochemistry, electroplating, electrolytic cell, Faraday's constant, stoichiometry]
---

## What electroplating is

The most common job for an [electrolytic cell](electrolysis.md) is **electroplating**: using a power
supply to coat an object with a thin layer of metal (copper, silver, chromium, gold…).

**Electroplating**
:   Using an electrolytic cell to reduce metal ions from a solution onto an object at the cathode, coating
    it with a thin layer of that metal.

The setup for copper plating:

- The object to plate is the **cathode**: $\ce{Cu^2+(aq) + 2e- -> Cu(s)}$ builds up on it.
- A bar of the plating metal is the **anode**: $\ce{Cu(s) -> Cu^2+(aq) + 2e-}$ dissolves and
  replaces the ions used up, so the solution stays the same strength (see
  [CuSO₄ with copper electrodes](electrolysis.md#electrolysis-of-cuso4)).

```apparatus
parts:
  - type: electrolytic-cell
    left: "Cu bar (anode)"
    right: "Object (cathode)"
    liquid: blue
    particles: [{text: "Cu^{2+}", n: 4}, {text: "SO4^{2-}", n: 4, color: 2}]
labels:
  - {text: "Cu → Cu^{2+} + 2e^{-}", to: electrolytic-cell.left_electrode, side: left}
  - {text: "Cu^{2+} + 2e^{-} → Cu(s)", to: electrolytic-cell.right_electrode, side: right}
caption: "Copper plating: the Cu bar dissolves, and copper builds up on the object"
```

## How much metal is deposited?

The amount of metal depends only on **how many electrons** pass through the cell, and that comes
from the current and the time.

**Ampere** (A)
:   The unit of electric current: one coulomb of charge passing a point every second
    ($1\ A = 1\ \frac{C}{s}$).

**Coulomb** (C)
:   The unit of electric charge; one mole of electrons carries $96485\ C$.

!!! formula memorize "Charge transported"
    $$q = I\cdot t \qquad\qquad \text{ampere}\cdot\text{seconds} = \text{coulombs (C)}$$

    $I$ = current (A), $t$ = time (**seconds**), $q$ = charge transported (C).

!!! formula "Faraday's constant (as a conversion factor)"
    $$F = \frac{96485\ C}{1\ mol\ e^-}$$

    To transfer 1 mol of electrons from the anode to the cathode requires $96485\ C$.

From the charge, it's ordinary [stoichiometry](../01-foundations-1/stoichiometry.md), with the
balanced half-reaction giving the mole ratio of electrons to metal:

$$\text{min} \rightarrow \text{s} \xrightarrow{\ \times\,A\ } C \xrightarrow{\ \div\,96485\ } mol\ e^- \xrightarrow{\text{half-reaction}} mol\ \text{metal} \xrightarrow{\ \times\,\text{molar mass}\ } g$$

- Tagging units is essential: write every unit and cancel it. {.star}
- "How much" always means **grams** unless the question says otherwise.
- Time must be in **seconds**, because an ampere is coulombs per *second*.

## Example: plating copper

!!! example "Example: 10 amps for 20 minutes through a Cu²⁺ solution"
    If 10 amps of current is passed for 20 minutes through a cell containing a $\ce{Cu^2+}$ solution,
    how much copper metal is deposited?

    **1. Time in seconds**

    $$\frac{20\ \cancel{min}}{1}\cdot\frac{60\ s}{1\ \cancel{min}} = 1200\ s$$

    **2. Charge transported**

    $$q = I\cdot t = (10\ A)\cdot(1200\ s) = 12000\ C$$

    **3. Balance the half-cell reaction**

    $$\ce{Cu^2+ + 2e- -> Cu(s)} \qquad 2\ mol\ e^- \text{ per } 1\ mol\ Cu$$

    **4. Stoichiometry: C → mol e⁻ → mol Cu → g Cu**

    $$12000\ \cancel{C}\cdot\frac{1\ \cancel{mol\ e^-}}{96485\ \cancel{C}}\cdot\frac{1\ \cancel{mol\ Cu}}{2\ \cancel{mol\ e^-}}\cdot\frac{63.55\ g\ Cu}{1\ \cancel{mol\ Cu}} = \boxed{3.95\ g\ Cu}$$

    (12000 C is $0.124\ mol\ e^-$, which makes $0.0622\ mol$ Cu.)

The same chain works backwards: to find the **time** needed for a given mass, go
g → mol metal → mol e⁻ → C, then divide by the current. {.star}
