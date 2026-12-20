---
title: Electron Configuration
unit: 1
description: How electrons are arranged into orbitals — subshell capacities, Hund's rule, the Aufbau diagonal chart, and writing the configuration of an atom and its ion (Zn and Zn²⁺).
sources:
  - {nb: "1", pages: "119-120"}
dates: ["12/17/26"]
tags: [electron configuration, orbitals, Hund's rule, Aufbau principle, valence electrons]
---

An atom's electrons are **configured** (arranged) into orbitals in a fixed order. Writing that
order out is the **electron configuration** of the atom. This was a review in class, because it is
needed again for ions, periodic trends and bonding.

## Shells, subshells and orbitals

Electrons sit in **energy levels** (shells, $n = 1, 2, 3, \dots$). Each shell is split into
**subshells** (s, p, d, f), and each subshell is made of **orbitals**. Every orbital holds at most
**2 electrons**, so the number of orbitals sets how many electrons a subshell can hold.

| Subshell | Orbitals (boxes) | Max e⁻ | First appears in |
|---|---|---|---|
| s | 1 | 2 | $n = 1$ |
| p | 3 | 6 | $n = 2$ |
| d | 5 | 10 | $n = 3$ |
| f | 7 | 14 | $n = 4$ |

!!! formula memorize "Subshell capacities"
    $$s^2 \qquad p^6 \qquad d^{10} \qquad f^{14}$$

    $\text{max } e^- = 2\cdot(\text{number of orbitals})$, because each orbital holds $2\ e^-$.

Drawn as boxes (one box per orbital, one arrow per electron), the four subshells completely full look
like this:

```orbitals
boxes:
  - {sub: 1s, e: 2, label: "s^{2}"}
  - {sub: 2p, e: 6, label: "p^{6}"}
  - {sub: 3d, e: 10, label: "d^{10}"}
  - {sub: 4f, e: 14, label: "f^{14}"}
caption: Each box is an orbital; the two electrons in a box have opposite spins (↑↓).
```

A configuration is written as the subshell, with the number of electrons in it as a superscript:
$1s^2\ 2s^2\ 2p^6 \dots$ The superscripts always add up to the number of electrons.

## Hund's rule

Inside one subshell (for example the three 2p orbitals), the boxes all have the same energy.
Electrons spread out first: **each orbital gets one electron before any orbital gets a second one**,
and the single electrons all point the same way. Pairing only starts once every box has one.

```orbitals
boxes:
  - {sub: 2p, e: 3}
  - {sub: 2p, e: 4}
  - {sub: 2p, e: 3, arrows: [ud, u, ""], wrong: true}
caption: 2p³ puts one electron in each box; the 4th electron is the first to pair. Pairing early (crossed out) breaks Hund's rule.
```

∴ nitrogen ($2p^3$) has 3 unpaired electrons, while oxygen ($2p^4$) has only 2.

## Aufbau rule

**Aufbau** (German for "building up") means **low-energy orbitals fill first**. The catch is that
the subshells don't fill strictly shell by shell: $4s$ is lower in energy than $3d$, so it fills
first. The diagonal chart gives the right order every time.

!!! memorize "The Aufbau diagram — know the diagram!"
    Write the subshells in rows ($1s$; $2s\ 2p$; $3s\ 3p\ 3d$; …), then follow the diagonal arrows
    from the top, each one from upper right to lower left:

    ```orbitals
    chart: aufbau
    caption: Follow the arrows in order (1, 2, 3, …); each diagonal is read from upper right to lower left.
    ```

Know how to draw the diagram from memory — it's faster than memorizing the order. {.star}

Reading the arrows in order gives the full filling order:

$$1s\ 2s\ 2p\ 3s\ 3p\ 4s\ 3d\ 4p\ 5s\ 4d\ 5p\ 6s\ 4f\ 5d\ 6p\ 7s\ 5f\ 6d\ 7p$$

## Atoms and their ions

To write a configuration, fill subshells in Aufbau order until all the electrons are used. Then it
is usually rewritten **by energy level** (all of $n = 3$ together, and so on), which makes the
outermost shell easy to see.

!!! example "Example: Zinc (Zn) and the zinc ion (Zn²⁺)"
    Zn is element 30, so a neutral atom has $30\ e^-$.

    **Filling order** (follow the diagram until 30 electrons are placed):

    $$1s^2\ 2s^2\ 2p^6\ 3s^2\ 3p^6\ 4s^2\ 3d^{10}$$

    Check: $2 + 2 + 6 + 2 + 6 + 2 + 10 = 30\ e^-$ $\checkmark$

    ```orbitals
    chart: aufbau
    stop: 3d
    rows: 4
    caption: For Zn the filling stops after 3d¹⁰ (highlighted).
    ```

    **By energy level** (same electrons, grouped by shell):

    $$1s^2\ \ 2s^2\,2p^6\ \ 3s^2\,3p^6\,3d^{10}\ \ \underbrace{4s^2}_{\text{valence shell}}$$

    The highest shell is $n = 4$, so the **valence shell** is $4s^2$ (2 valence electrons).

    ```orbitals
    boxes:
      - {sub: 3d, e: 10}
      - {sub: 4s, e: 2}
    caption: The outer part of zinc's configuration — a full 3d subshell and two 4s electrons.
    ```

    **The ion:** to make $\ce{Zn^2+}$, remove $2\ e^-$. They come off the **valence shell**, so the
    two $4s$ electrons go:

    $$\ce{Zn^2+}:\ 1s^2\ 2s^2\,2p^6\ 3s^2\,3p^6\,3d^{10} \qquad (28\ e^-)$$

    ∴ $\ce{Zn^2+}$ has no electrons left in $n = 4$.

Electrons are removed from the valence shell (highest $n$) to make ions — so transition metals lose
their $4s$ electrons before any $3d$ electrons, even though $4s$ filled first. {.star}

The same steps work for any transition metal. Iron (Fe, $26\ e^-$) is
$1s^2\ 2s^2\,2p^6\ 3s^2\,3p^6\,3d^6\ 4s^2$; $\ce{Fe^2+}$ loses the two $4s$ electrons
($\dots 3d^6$), and $\ce{Fe^3+}$ also loses one $3d$ electron ($\dots 3d^5$).

## Vocabulary

**Electron configuration**
:   The arrangement of an atom's (or ion's) electrons in its orbitals, written as subshells with the
    number of electrons as superscripts, e.g. $1s^2\ 2s^2\ 2p^6$.

**Orbital**
:   A region where electrons are found; drawn as one box. Each orbital holds at most 2 electrons of
    opposite spin. An s subshell has 1 orbital, p has 3, d has 5 and f has 7.

**Hund's rule**
:   Within a subshell, each orbital gets one electron before any orbital gets a second; pairing
    begins only after every orbital has one.

**Aufbau rule**
:   Electrons fill the lowest-energy orbitals first, in the order given by the diagonal chart
    (so $4s$ fills before $3d$).

**Valence shell**
:   The outermost (highest $n$) occupied energy level of an atom. Its electrons are the valence
    electrons, and they are the ones removed first when the atom forms a positive ion.
