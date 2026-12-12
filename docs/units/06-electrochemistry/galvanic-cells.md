---
title: Galvanic (Voltaic) Cells
unit: 6
description: How a galvanic (voltaic) cell turns a spontaneous redox reaction into electricity — the Zn/Cu cell, anode and cathode, the salt bridge, active and inert electrodes, and cell notation.
sources:
  - {nb: "1", pages: "99-104, 109"}
  - {nb: "class-notes", pages: "116-117"}
dates: ["12/9/26"]
tags: [electrochemistry, galvanic cell, voltaic cell, anode, cathode, salt bridge, cell notation, redox]
---

!!! objective "Students will be able to"
    - Differentiate between the two types of electrochemical cells by determining if the redox
      reaction is spontaneous or non-spontaneous by calculating the cell potential $E^{\circ}_{cell}$.
    - Discuss the differences between galvanic/voltaic and electrolytic cells, and defend predictions
      about which electrode will oxidize or reduce based on a
      [standard reduction potential table](reduction-potentials.md#standard-reduction-potential-table).

!!! teacher "Ms. Boppana"
    "Some of you work hard, some of you hardly work."

## The big idea

In every redox reaction, electrons move from the substance being oxidized to the substance being
reduced. If the two substances touch, the electrons jump straight across and the energy is lost as
heat. An **electrochemical cell** keeps the two halves apart and makes the electrons travel through a
wire instead — and a stream of electrons through a wire is an electric current.

Electrochemistry is built on redox, so these are worth reviewing first:

- [Oxidation vs. reduction](../02-foundations-2/oxidation-numbers.md#oxidation-vs-reduction) and
  [oxidation numbers](../02-foundations-2/oxidation-numbers.md)
- Balancing [half-reactions](../02-foundations-2/balancing-redox.md#half-reactions) and
  [redox reactions](../02-foundations-2/balancing-redox.md) in acidic and basic solutions

## Two types of electrochemical cells

Every cell is one of two kinds, and the sign of $E^{\circ}_{cell}$ tells you which.

| | Galvanic (voltaic) cell | Electrolytic cell |
|---|---|---|
| $E^{\circ}_{cell}$ | positive ($> 0$) | negative ($< 0$) |
| Reaction | spontaneous | non-spontaneous (forced) |
| Energy | chemical → electrical (it *is* a battery) | electrical → chemical (it *needs* a power supply) |
| Example | Zn/Cu cell, $E^{\circ}_{cell} = +1.10\ V$ | [electrolysis of water](electrolysis.md#electrolysis-of-water), $E^{\circ}_{cell} = -1.23\ V$ |

**Galvanic (voltaic) cell**
:   An electrochemical cell in which a spontaneous redox reaction ($E^{\circ}_{cell} > 0$) produces an
    electric current.

**Electrolytic cell**
:   An electrochemical cell in which a power supply forces a non-spontaneous redox reaction
    ($E^{\circ}_{cell} < 0$) to happen.

## Anode and cathode

The two electrodes are named by what happens at them, in *both* kinds of cell.

**Anode**
:   The electrode where oxidation takes place, so electrons leave the cell's chemistry there.

**Cathode**
:   The electrode where reduction takes place, so electrons are used up there.

<div class="mnemonic" markdown>

| Electrode | Reaction | Memory trick |
|---|---|---|
| **A**node | **O**xidation | both start with a vowel |
| **C**athode | **R**eduction | both start with a consonant |

</div>

Electrons always travel through the wire **from the anode to the cathode**. {.star}

## The Zn/Cu cell

The classic galvanic cell uses zinc metal and copper(II) ions:

$$\ce{Zn(s) + Cu^2+(aq) -> Zn^2+(aq) + Cu(s)}$$

Splitting it into half-reactions shows who gives electrons and who takes them:

| | Anode (oxidation) | Cathode (reduction) |
|---|---|---|
| Half-reaction | $\ce{Zn(s) -> Zn^2+(aq) + 2e-}$ | $\ce{Cu^2+(aq) + 2e- -> Cu(s)}$ |
| Reduction potential | $E^{\circ} = -0.76\ V$ | $E^{\circ} = +0.34\ V$ |
| What you see | the Zn bar gets lighter | copper plates onto the Cu bar |

$\ce{Cu^2+}$ has the more positive reduction potential, so it is the one that gets reduced, and Zn is
forced to be oxidized. Using the method on
[Standard Reduction Potentials](reduction-potentials.md#calculating-the-cell-potential):

$$E^{\circ}_{cell} = E^{\circ}_{cathode} - E^{\circ}_{anode} = 0.34\ V - (-0.76\ V) = +1.10\ V$$

∴ The reaction is spontaneous: this is a galvanic cell.

Reduction tables only list reductions. To use one for the anode, reverse the half-reaction **and**
the sign of its potential (that gives the oxidation potential). College Board is tricky — always
check whether a question gives oxidation or reduction potentials. {.star}

## Building the cell

Zn and $\ce{Cu^2+}$ can't share a beaker — the copper ions would just plate onto the zinc directly.
So each half-reaction gets its own compartment, called a **half-cell**:

| Ionic compound solutions in the reaction | Compartments |
|---|---|
| 2 different ones (here: a $\ce{Zn^2+}$ salt and a $\ce{Cu^2+}$ salt) | 2 half-cells (2 beakers) |
| just 1 | 1 compartment |

Then three connections finish the circuit:

1. A **zinc electrode** in a $\ce{Zn^2+}$ solution (e.g. $\ce{ZnSO4}$) — the anode.
2. A **copper electrode** in a $\ce{Cu^2+}$ solution (e.g. $\ce{CuSO4}$ or $\ce{Cu(NO3)2}$) — the cathode.
3. A **wire** between the electrodes for the electrons, and a **salt bridge** between the solutions
   for the ions.

```apparatus
parts:
  - type: galvanic-cell
    left: "Zn (anode)"
    right: "Cu (cathode)"
    left_liquid: clear
    left_particles: [{text: "Zn^{2+}", n: 3}, {text: "SO4^{2-}", n: 3, color: 2}]
    right_particles: [{text: "Cu^{2+}", n: 3}, {text: "SO4^{2-}", n: 3, color: 2}]
labels:
  - {text: Salt bridge, to: galvanic-cell.bridge, side: right}
  - {text: "Zn → Zn^{2+} + 2e^{-}", to: galvanic-cell.left_liquid, side: bottom, offset: [50, 0]}
  - {text: "Cu^{2+} + 2e^{-} → Cu", to: galvanic-cell.right_liquid, side: bottom, offset: [-50, 0]}
caption: "Zn/Cu galvanic cell: electrons flow through the wire from Zn to Cu"
```

### Active electrodes

In the Zn/Cu cell, both electrodes are part of the reaction itself: zinc atoms leave the anode as
ions, and copper ions become atoms on the cathode.

**Active electrode**
:   An electrode made of a metal that is part of the cell's redox reaction (like Zn and Cu in the Zn/Cu
    cell), so it is used up or deposited.

### The salt bridge

Without a salt bridge the cell stops almost immediately. The anode beaker fills with new
$\ce{Zn^2+}$ ions (**excess +**), and the cathode beaker loses $\ce{Cu^2+}$ ions (**excess −**). The
built-up charge pushes back on the electrons until the current stops.

**Salt bridge**
:   A U-tube filled with a gel of non-reactive ions that joins the two half-cells; its ions flow out
    into each beaker to cancel the charge that builds up, so the cell keeps working.

| Half-cell | Charge that builds up | Ions that flow in from the bridge |
|---|---|---|
| Anode (oxidation) | $+$ (new $\ce{Zn^2+}$) | negative ions (anions) |
| Cathode (reduction) | $-$ ($\ce{Cu^2+}$ used up) | positive ions (cations) |

```apparatus
parts:
  - type: galvanic-cell
    electrons: none
    left_liquid: clear
    left_particles: [{text: "+", n: 5}, {text: "−", n: 2, color: 2}]
    right_particles: [{text: "−", n: 5, color: 2}, {text: "+", n: 2}]
labels:
  - {text: "Gel of\nnon-reactive ions", to: galvanic-cell.bridge, side: right}
  - {text: "Anions flow in\n(cancel the +)", to: galvanic-cell.left_liquid, side: bottom, offset: [50, 0]}
  - {text: "Cations flow in\n(cancel the −)", to: galvanic-cell.right_liquid, side: bottom, offset: [-50, 0]}
caption: The salt bridge keeps both half-cells neutral
```

The bridge's ions must be **non-reactive** (like $\ce{K+}$ and $\ce{NO3^-}$), so they balance charge
without joining the redox reaction. {.star}

## Inert electrodes

Some redox reactions have no solid metal to use as an electrode — for example, permanganate
oxidizing iodide in acid:

$$\ce{2MnO4^- + 16H+ + 10I^-(aq) -> 2Mn^2+(aq) + 5I2(s) + 8H2O}$$

Every species here is an ion or a nonmetal, so the electrons need something to travel through. An
**inert electrode** (graphite or platinum) does the job: it carries electrons but never reacts.

**Inert electrode**
:   An electrode (graphite or platinum) that conducts electrons but does not take part in the reaction;
    used when the redox reaction doesn't contain any metals.

## Cell notation

Instead of drawing the whole apparatus, a cell can be written on one line, **anode on the left,
cathode on the right**.

!!! formula "Cell notation"
    $$\underbrace{\ce{Zn(s)} \mid \ce{Zn^2+(aq)}}_{\text{anode (oxidation)}} \parallel \underbrace{\ce{Cu^2+(aq)} \mid \ce{Cu(s)}}_{\text{cathode (reduction)}}$$

    "|" single line = a phase boundary (e.g. solid $\ce{Fe(s)}$ touching $\ce{Fe^2+(aq)}$);
    "‖" double line = the salt bridge (e.g. $\ce{Fe^2+} \parallel \ce{Ag+}$).

**Cell notation**
:   A one-line way to write a cell, anode on the left and cathode on the right, with a single line "|"
    for a phase boundary and a double line "‖" for the salt bridge.

Read from left to right, it follows the electrons: out of the Zn electrode, across the cell, into the
Cu electrode. With inert electrodes, the electrode material goes at the two ends, and species in the
same solution are separated by commas:

$$\text{graphite} \mid \ce{I^-} \mid \ce{I2} \parallel \ce{H+(aq)}, \ce{MnO4^-(aq)}, \ce{Mn^2+(aq)} \mid \text{graphite}$$
