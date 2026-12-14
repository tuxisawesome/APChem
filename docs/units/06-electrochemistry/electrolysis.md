---
title: Electrolysis
unit: 6
description: Electrolytic cells use a power supply to force non-spontaneous redox reactions — electrolysis of water (E°cell = −1.23 V), molten vs. dilute vs. concentrated NaCl, why Cl₂ forms instead of O₂, and electrolysis of CuCl₂ and CuSO₄ solutions.
sources:
  - {nb: "1", pages: "107-108, 110-113"}
  - {nb: "class-notes", pages: "118-135"}
dates: ["12/9/26", "12/10/26"]
tags: [electrochemistry, electrolysis, electrolytic cell, inert electrode, cell potential, non-spontaneous]
---

## Electrolytic cells

A galvanic cell runs "downhill" on its own. An **electrolytic cell** pushes a reaction "uphill": the
reaction has $E^{\circ}_{cell} < 0$, so it will not happen by itself, and a **power supply** (PS) has to
pump electrons through it.

**Electrolysis**
:   Using an electric current from a power supply to force a non-spontaneous redox reaction
    ($E^{\circ}_{cell} < 0$) to happen in an electrolytic cell.

What stays the same and what changes compared with a [galvanic cell](galvanic-cells.md):

| | Galvanic cell | Electrolytic cell |
|---|---|---|
| Oxidation happens at the… | anode | anode |
| Reduction happens at the… | cathode | cathode |
| $E^{\circ}_{cell}$ | $> 0$ | $< 0$ |
| What drives the electrons | the reaction itself | the power supply |

The power supply must provide **at least** $\left|E^{\circ}_{cell}\right|$ volts, or nothing happens. {.star}

!!! example "Example: running the Zn/Cu cell backwards"
    Reverse the [Zn/Cu galvanic cell](galvanic-cells.md#the-zncu-cell):

    $$\ce{Cu(s) + Zn^2+(aq) -> Cu^2+(aq) + Zn(s)}$$

    Now Cu is oxidized (anode) and $\ce{Zn^2+}$ is reduced (cathode):

    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = -0.76\ V - (0.34\ V) = -1.10\ V$$

    ∴ Non-spontaneous: the power supply must push with at least $+1.10\ V$ — exactly the voltage the
    forward cell produced.

```apparatus
parts:
  - type: galvanic-cell
    power: true
    left: "Cu anode"
    right: "Zn cathode"
    left_particles: [{text: "Cu^{2+}", n: 3}, {text: "SO4^{2-}", n: 3, color: 2}]
    right_liquid: clear
    right_particles: [{text: "Zn^{2+}", n: 3}, {text: "SO4^{2-}", n: 3, color: 2}]
labels:
  - {text: "PS: at least\n+1.10 V", to: galvanic-cell.power, side: right}
caption: The same two half-cells, but the power supply drives the electrons the other way
```

## Electrolysis of water

Water does not fall apart into $\ce{H2}$ and $\ce{O2}$ on its own, but a power supply and two inert
platinum electrodes can force it:

$$\ce{2H2O(l) -> 2H2(g) + O2(g)}$$

Water contains a few $\ce{H+}$ and $\ce{OH^-}$ ions ($\ce{HOH <=> H+ + OH^-}$). Each electrode takes care
of one of them:

- At the **cathode**, water/hydrogen is reduced to $\ce{H2}$ gas.
- At the **anode**, hydroxide is oxidized to $\ce{O2}$ gas.

!!! formula memorize "Electrolysis of water: half-cell reactions"
    **Cathode (reduction)**

    $$\ce{4H2O + 4e- -> 2H2(g) + 4OH^-} \qquad E^{\circ}_{cathode} = -0.83\ V$$

    **Anode (oxidation)**

    $$\ce{4OH^- -> O2(g) + 2H2O + 4e-} \qquad E^{\circ}_{anode} = +0.40\ V$$

    Both are written for **4 mol e⁻**, the number transferred per $\ce{O2}$.

!!! formula memorize "Electrolysis of water: cell potential"
    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = -0.83\ V - 0.40\ V = -1.23\ V$$

    Negative, so the reaction is non-spontaneous: the power supply must give at least $1.23\ V$.

```apparatus
parts:
  - type: electrolytic-cell
    left: "Anode: O2"
    right: "Cathode: H2"
    particles: [{text: "H2O", n: 3}, {text: "H^{+}", n: 2, color: 2}, {text: "OH^{-}", n: 2, color: 3}]
labels:
  - {text: "PS: at least\n1.23 V", to: electrolytic-cell.power, side: right}
  - {text: "HOH ⇌ H^{+} + OH^{-}", to: electrolytic-cell.liquid, side: right}
caption: Electrolysis of water with inert Pt electrodes
```

Counting electrons predicts the gas volumes: 4 e⁻ make $\ce{2H2}$ but only $\ce{1O2}$, so the
cathode makes **twice as much gas** as the anode. {.star}

### Why add an electrolyte

Pure water barely conducts — it has so few ions that the electrolysis crawls. Ions also pile up near
the electrodes ($\ce{H+}$ at the anode, $\ce{OH^-}$ at the cathode) and block more current. Dissolving
an **electrolyte** fixes both problems: its ions carry the current and cancel the buildup.

The catch: the electrolyte's own ions must *lose* the competition with water at both electrodes, or
they'll react instead.

| Electrode | Competitor from the electrolyte | Why water still wins | Good choices |
|---|---|---|---|
| Cathode | the cation | Group 1 and 2 cations are much harder to reduce than water (e.g. $\ce{Na+}$: $-2.71\ V$) | $\ce{Li+}$, $\ce{Na+}$, $\ce{K+}$, $\ce{Rb+}$, $\ce{Cs+}$, $\ce{Mg^2+}$, $\ce{Ca^2+}$, $\ce{Sr^2+}$, $\ce{Ba^2+}$ |
| Anode | the anion | sulfate is very hard to oxidize | $\ce{SO4^2-}$ ($\ce{H2SO4}$, $\ce{Na2SO4}$), or $\ce{OH^-}$ itself ($\ce{KOH}$, $\ce{NaOH}$) |

The anode half-reaction can also be balanced in acid: $\ce{2H2O -> O2(g) + 4H+ + 4e-}$
($E^{\circ} = +1.23\ V$ for the reduction). Only add two half-reactions balanced the same way — both
in acid or both in base.

## Electrolysis of NaCl

The products of electrolyzing NaCl depend on **how much water is around**, because water competes with
both ions. Inert graphite or platinum electrodes are used.

| | Molten NaCl | Dilute NaCl(aq) | Concentrated NaCl(aq) (brine) |
|---|---|---|---|
| Species present | only $\ce{Na+}$ and $\ce{Cl^-}$ (no water) | mostly water, a little NaCl | lots of $\ce{Na+}$ and $\ce{Cl^-}$, less water |
| Cathode (reduction) | $\ce{Na+ + e- -> Na(l)}$ — nothing else to reduce | water: $\ce{2H2O + 2e- -> H2 + 2OH^-}$ | water again; $\ce{Na+}$ is a spectator |
| Anode (oxidation) | $\ce{2Cl^- -> Cl2(g) + 2e-}$ | water/$\ce{OH^-}$ → mostly $\ce{O2}$ | $\ce{2Cl^- -> Cl2(g) + 2e-}$ — the many $\ce{Cl^-}$ win |
| Products | Na metal + $\ce{Cl2}$ | $\ce{H2}$ + $\ce{O2}$ (basically water electrolysis) | $\ce{H2}$ + $\ce{Cl2}$ + NaOH |

In water, $\ce{Na+}$ is **never** reduced: water ($-0.83\ V$) is far easier to reduce than
$\ce{Na+}$ ($-2.71\ V$). Even if Na did form, it would react with the water to make $\ce{H2}$
anyway. {.star}

```apparatus
parts:
  - type: electrolytic-cell
    left: "Anode: Cl2"
    right: "Cathode: H2"
    particles: [{text: "Na^{+}", n: 3}, {text: "Cl^{-}", n: 4, color: 2}, {text: "H2O", n: 2, color: 3}]
labels:
  - {text: "2Cl^{-} → Cl2 + 2e^{-}", to: electrolytic-cell.left_electrode, side: left}
  - {text: "2H2O + 2e^{-} → H2 + 2OH^{-}", to: electrolytic-cell.right_electrode, side: right}
caption: "Electrolysis of brine: Na⁺ and OH⁻ stay behind as NaOH"
```

!!! formula "Electrolysis of brine (concentrated NaCl)"
    $$\ce{2NaCl(aq) + 2H2O(l) -> H2(g) + Cl2(g) + 2NaOH(aq)}$$

    Net ionic ($\ce{Na+}$ is a spectator): $\ce{2H2O(l) + 2Cl^-(aq) -> 2OH^-(aq) + H2(g) + Cl2(g)}$

Brine electrolysis is a big industrial process (the "chlor-alkali" industry) because all three
products are useful. A few things you can observe:

- The solution turns **basic** as $\ce{OH^-}$ forms: universal indicator goes from green (~pH 7) to
  blue-purple.
- Electron counting predicts $\ce{H2 : Cl2}$ = 1 : 1 by volume (2 e⁻ each), but you collect a bit
  less $\ce{Cl2}$: it dissolves slightly in water and reacts with the NaOH (making NaOCl, bleach).

| Gas | Made at | Test |
|---|---|---|
| Hydrogen | cathode (−) | colorless; a lit splint gives a squeaky pop |
| Chlorine | anode (+) | pale green; turns damp blue litmus red, then bleaches it white |

### Why Cl₂ is produced at the anode more than O₂ {#why-cl2-not-o2}

The table says $\ce{OH^-}$ should be oxidized first — it gives up electrons more easily than
$\ce{Cl^-}$:

| Oxidation at the anode | Oxidation potential | Under standard conditions |
|---|:-:|---|
| $\ce{4OH^- -> O2 + 2H2O + 4e-}$ | $-0.40\ V$ | easier ✓ |
| $\ce{2Cl^- -> Cl2 + 2e-}$ | $-1.36\ V$ | harder |

But brine is **not** at standard conditions. $[\ce{Cl^-}]$ is huge and $[\ce{OH^-}]$ is tiny. By
Le Chatelier's principle, all that $\ce{Cl^-}$ pushes $\ce{Cl2 + 2e- <=> 2Cl^-}$ to the left, which
makes the reduction potential of $\ce{Cl2}$ less positive (the [Nernst equation](free-energy-cell-potential.md#nernst-equation)
shows exactly this). The $\ce{Cl^-}$ ions become more willing to give up electrons, and they also
simply outnumber $\ce{OH^-}$ at the electrode surface.

∴ In concentrated NaCl, $\ce{Cl2}$ is the main anode gas, with only traces of $\ce{O2}$.

The balance shifts back as the electrolysis goes on: $\ce{Cl^-}$ gets used up while $\ce{OH^-}$ builds
up, so more and more $\ce{O2}$ forms. In very dilute NaCl, $\ce{O2}$ wins from the start. {.star}

## Single-cell electrolysis

With only **one** ionic compound in solution, there's only one solution, so both electrodes sit in a
single compartment — no salt bridge needed.

| Ionic compounds in the solution(s) | Compartments |
|---|---|
| two different ones | 2 (with a salt bridge) |
| one | 1 |

At each electrode, list **every** species that could react (including water), then pick the winner:

- **Cathode:** the species with the **highest** reduction potential is reduced.
- **Anode:** the species that is easiest to oxidize — unless concentration tips the balance, as with
  $\ce{Cl^-}$ above.

### Electrolysis of CuCl₂ solution {#electrolysis-of-cucl2}

$\ce{CuCl2(aq)}$ contains $\ce{Cu^2+}$, $\ce{Cl^-}$ and water. The competitors at each electrode:

| Electrode | Candidate half-reactions ($E^{\circ}$ as reductions) | Winner |
|---|---|---|
| Cathode | $\ce{Cu^2+ + 2e- -> Cu(s)}$ ($+0.34\ V$) vs. $\ce{2H2O + 2e- -> H2 + 2OH^-}$ ($-0.83\ V$) | $\ce{Cu^2+}$: much higher potential, so copper plates out (only a little $\ce{H2}$) |
| Anode | $\ce{2Cl^- -> Cl2 + 2e-}$ ($+1.36\ V$) vs. $\ce{4OH^- -> O2 + 2H2O + 4e-}$ ($+0.40\ V$) | $\ce{Cl^-}$: far more $\ce{Cl^-}$ than $\ce{OH^-}$ (see [above](#why-cl2-not-o2)), so mostly $\ce{Cl2}$ with traces of $\ce{O2}$ |

```apparatus
parts:
  - type: electrolytic-cell
    left: "Anode"
    right: "Cathode"
    liquid: blue
    particles: [{text: "Cu^{2+}", n: 3}, {text: "Cl^{-}", n: 4, color: 2}, {text: "H2O", n: 2, color: 3}]
labels:
  - {text: "2Cl^{-} → Cl2 + 2e^{-}", to: electrolytic-cell.left_electrode, side: left}
  - {text: "Cu^{2+} + 2e^{-} → Cu(s)", to: electrolytic-cell.right_electrode, side: right}
caption: "Electrolysis of CuCl₂(aq): copper at the cathode, chlorine at the anode"
```

!!! example "Example: E°cell for the electrolysis of CuCl₂"
    Cathode: $\ce{Cu^2+ + 2e- -> Cu}$, $E^{\circ}_{cathode} = 0.34\ V$.
    Anode: $\ce{2Cl^- -> Cl2 + 2e-}$, $E^{\circ}_{anode} = 1.36\ V$ (as a reduction).

    $$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = 0.34\ V - 1.36\ V = -1.02\ V$$

    ∴ Non-spontaneous: the power supply must give at least $1.02\ V$.

### Electrolysis of CuSO₄ solution {#electrolysis-of-cuso4}

$\ce{CuSO4(aq)}$ behaves like $\ce{CuCl2}$ at the cathode, but sulfate can't be oxidized, so the
anode depends on what the anode is made of.

| Electrodes | Cathode | Anode | Blue color of $\ce{Cu^2+}$ |
|---|---|---|---|
| Inert (graphite or Pt) | $\ce{Cu^2+ + 2e- -> Cu(s)}$: copper plates out | water is oxidized: $\ce{2H2O -> O2(g) + 4H+ + 4e-}$ | fades as $\ce{Cu^2+}$ is used up |
| Copper | $\ce{Cu^2+ + 2e- -> Cu(s)}$: copper plates out | the anode itself dissolves: $\ce{Cu(s) -> Cu^2+ + 2e-}$ | stays the same |

- With an **inert** anode, the only things that can be oxidized are water and the few $\ce{OH^-}$
  ions, so you see $\ce{O2}$ bubbles, and the solution slowly turns acidic.
- With a **copper** anode, copper metal is easier to oxidize than water, so the anode dissolves
  instead. Every $\ce{Cu^2+}$ made at the anode replaces one plated out at the cathode (2 e⁻ each),
  so the mass lost by the anode equals the mass gained by the cathode. This is how copper is purified
  and how objects are copper-plated ([Electroplating](electroplating.md)).

!!! teacher "Ms. Boppana"
    "You ASSALT me by not knowing salt."
