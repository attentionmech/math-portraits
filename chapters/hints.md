---
slug: hints
title: Hints to the exercises
subtitle: a nudge, not a solution
---

## Chapter 1 · The Platonic Solids

::: hint h1-1
Faces: $12 \times 5$. Corners: $20 \times 3$. Edges: $30 \times 2$. By axis type: the 12 faces give 6 axes with four non-trivial turns each (24). The 20 corners give 10 axes with two turns each (20). The 30 edges give 15 axes with one half-turn each (15). Add the identity. It is the same tally as the icosahedron, with corners and faces swapped, as duality predicts.
:::

::: hint h1-2
In coordinates, $A$ sends $(x,y,z) \mapsto (-y, x, z)$ and $B$ sends $(x,y,z) \mapsto (x, -z, y)$. So "$A$ then $B$" sends $(x,y,z) \mapsto (-y, -z, x)$. A fixed point needs $x = -y$, $y = -z$, $z = x$, so the corners $\pm(1,-1,1)$ stay put. Apply the map three times and you get back $(x,y,z)$, so it is a third of a turn.
:::

::: hint h1-3
A half-turn about the unit vector $a$ sends $v \mapsto 2(a\cdot v)\,a - v$. If it sends the line through $e$ to the line through $e$, then either $a$ is parallel to $e$ or $a$ is perpendicular to $e$. If it sends $e$ to a perpendicular line $e'$, work out what that forces: $a$ lies in the plane of $e, e'$, at 45° to both. Since no two 2-fold axes meet at 45°, the axis must be one of the frame's three lines. Each axis lies in exactly one frame.
:::

::: hint h1-4
If $g$ and $h$ give the same shuffle, then "$g$, then undo $h$" fixes every diagonal. So it is enough to show that only the identity fixes all four diagonals. Such a rotation sends each corner $v$ to $v$ or $-v$. If it sends $v \mapsto -v$ but $w \mapsto w$, then $v\cdot w = -v\cdot w$, so $v \cdot w = 0$. But two corners of the cube never have dot product 0 (it is always $\pm1$ or $\pm3$). So either every corner is fixed, which is the identity, or every corner is negated, which is $v \mapsto -v$, a point reflection and not a rotation. For the even shuffles: the identity, the 8 third-turns about diagonals (3-cycles) and the 3 half-turns about face axes (double swaps). These are exactly the rotations of the tetrahedron with corners $(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)$.
:::

::: hint h1-5
One orbit is the two ends of the main axis (stabiliser of order $n$). The flip axes give $2n$ poles in two orbits of size $n$, each with stabiliser of order 2. Check: $(1 - \tfrac1n) + \tfrac12 + \tfrac12 = 2 - \tfrac{2}{2n}$. For odd $n$ each flip axis runs from a corner to the opposite edge midpoint, so the two orbits are "corner ends" and "edge ends". For even $n$ the flip axes run corner-to-corner or edge-to-edge, and those are the two orbits.
:::
