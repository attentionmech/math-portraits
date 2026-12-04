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

## Chapter 2 · Surfaces

::: hint h2-1
Globe: $V = 1$, $E = 1$ (the equator is a single edge from the vertex back to itself), $F = 2$ (two hemispheres, both discs). $1 - 1 + 2 = 2$. Octahedron: $6 - 12 + 8 = 2$.
:::

::: hint h2-2
Label the corners $0, \dots, 7$ and write down which corners each glued pair of edges identifies: each pair $x, x^{-1}$ matches start with start and end with end. Follow the identifications and you'll find a single class. Then $V = 1$, $E = 4$, $F = 1$. It also follows from the joining formula: $0 + 0 - 2$.
:::

::: hint h2-3
A corner with 5 equilateral triangles has gap $360° - 300° = 60°$. A corner with 6 has gap 0. By Descartes, the gaps total $360° \times 2 = 720°$. So the number of 5-corners is $720/60 = 12$.
:::

::: hint h2-4
A Möbius strip has $\chi = 0$ (from its square: $V = 2$, $E = 3$, $F = 1$). Sewing along a circle doesn't change $V - E$, so the result has $\chi = 0 + 0 = 0$. It contains a Möbius strip, so it is non-orientable. Non-orientable with $\chi = 0$: the Klein bottle.
:::

::: hint h2-5
In the middle third, the left and right ends are still glued with a twist (the twist sends height $y$ to $1-y$, which keeps the middle third in place), and its top and bottom are free: a Möbius strip. For the rest, flip the bottom third over and lay it just above the top third, so that the twisted top–bottom gluing becomes an ordinary join: one rectangle. The left–right gluing now folds each side edge of this rectangle in half onto itself, like zipping up a bag. Zipping an edge of a disc like that still leaves a disc. Its remaining edge is exactly the Möbius strip's boundary circle.
:::

## Chapter 3 · The Riemann Sphere

::: hint h3-1
$(1+2i)(3-i) = 3 - i + 6i - 2i^2 = 5 + 5i$. Its length is $\sqrt{50} = \sqrt5 \cdot \sqrt{10}$.
:::

::: hint h3-2
The solutions have length 1 and angles 0°, 120°, 240°. Three arrows of length 1 at 120° to each other, placed tip to tail, form an equilateral triangle and return to the start, so their sum is 0. Algebra: $z^3 - 1 = (z - 1)(z^2 + z + 1)$, and $\omega \neq 1$, so $\omega^2 + \omega + 1 = 0$.
:::

::: hint h3-3
For real $x$, the numbers $x - i$ and $x + i$ are mirror images in the real axis, so they have the same length, and the quotient has length 1. $0 \mapsto -1$, $i \mapsto 0$, $\infty \mapsto 1$. A point in the upper half is closer to $i$ than to $-i$, so the quotient has length less than 1: the upper half-plane goes inside the circle.
:::

::: hint h3-4
$r^2 = 1/\varphi^2$, and $\varphi^2 = \varphi + 1$. So $Z = \dfrac{1 - \varphi^2}{1 + \varphi^2} = \dfrac{-\varphi}{\varphi + 2}$. Square it and use $\varphi^2 = \varphi + 1$ again to get $\varphi^2/(\varphi + 2)^2 = 1/5$. The angle from the south pole is $\arccos(1/\sqrt5) \approx 63.43°$.
:::

::: hint h3-5
$R(A(z)) = \dfrac{-a/\bar z + b}{\bar b/\bar z + \bar a} = \dfrac{b\bar z - a}{\bar a \bar z + \bar b}$. For $A(R(z))$, take the conjugate of $R(z)$, which is $\dfrac{\bar a\bar z + \bar b}{-b\bar z + a}$, then apply $w \mapsto -1/w$. You get the same thing. For $z \mapsto 2z$: $A(2z) = -1/(2\bar z)$, but $2A(z) = -2/\bar z$. A rigid rotation must carry opposite points to opposite points, and a squeeze need not.
:::

## Chapter 4 · The Mandelbrot Set

::: hint h4-1
$\beta$ is the larger solution of $\beta^2 + c = \beta$. If $|x| \le \beta$ then $x^2 + c \le \beta^2 + c = \beta$, and $x^2 + c \ge c$. So it is enough to show $c \ge -\beta$. For $c \ge -\tfrac12$ this is clear, since $\beta \ge \tfrac12$. For $-2 \le c < -\tfrac12$, square $\sqrt{1 - 4c} \ge -1 - 2c$ (both sides positive) to get $c(c + 2) \le 0$, which holds. Since 0 lies in $[-\beta, \beta]$, the whole orbit does.
:::

::: hint h4-2
$c = -i$: $0, -i, -1 - i, i, -1 - i, i, \dots$, the mirror image of the orbit for $c = i$. In general $\overline{z^2 + c} = \bar z^2 + \bar c$, so the orbit for $\bar c$ is the mirror image of the orbit for $c$, and mirroring doesn't change lengths.
:::

::: hint h4-3
Expand both sides: each equals $z^4 + 2cz^2 - z + c^2 + c$. The 2-cycle points are the roots of $z^2 + z + c + 1$, so $a + b = -1$ and $ab = c + 1$. Over two steps, small distances are multiplied by $2a \cdot 2b = 4(c + 1)$.
:::

::: hint h4-4
$z_3 = (c^2 + c)^2 + c = c(c^3 + 2c^2 + c + 1)$. Writing $f(c) = c^3 + 2c^2 + c + 1$: $f(-1.76) \approx -0.017$ and $f(-1.75) \approx +0.016$, so there is a root in between. The other two roots are complex, about $-0.1226 \pm 0.7449i$, and complex roots come in mirror pairs, so there is only one real root.
:::

::: hint h4-5
$(2\cos\theta)^2 - 2 = 4\cos^2\theta - 2 = 2\cos 2\theta$. So the dynamics on $[-2, 2]$ is "double the angle". After $n$ steps the angle is $2^n\theta$. Write $\theta/\pi$ in binary: each step shifts the binary digits one place. The orbit settles only if those digits eventually repeat, which happens for rational $\theta/\pi$, and almost every number has no such pattern. Points outside $[-2, 2]$ escape: try $x = 2\cosh t$.
:::

## Chapter 5 · Quaternions and the 3-Sphere

::: hint h5-1
$(1 + 2i)(3j - k) = 3j - k + 6ij - 2ik = 3j - k + 6k + 2j = 5j + 5k$, with length $\sqrt{50} = \sqrt5 \cdot \sqrt{10}$. In the other order: $3j + 6ji - k - 2ki = 3j - 6k - k - 2j = j - 7k$. That's a different answer with the same length.
:::

::: hint h5-2
A square leaves remainder 0, 1 or 4 when divided by 8 (check $0^2, 1^2, \dots, 7^2$). Adding three of these can give remainders 0, 1, 2, 3, 4, 5 or 6, but never 7.
:::

::: hint h5-3
$q = \cos 45° + \sin 45°\,k = (1 + k)/\sqrt2$, with $\bar q = (1 - k)/\sqrt2$. Then $q\,i\,\bar q = \tfrac12(1 + k)\,i\,(1 - k) = \tfrac12(i + j)(1 - k) = \tfrac12(i + j + j - i) = j$. In the same way $q\,j\,\bar q = -i$.
:::

::: hint h5-4
Write $q = \cos\alpha + \sin\alpha\,u$ with $u^2 = -1$. Then $u$ behaves exactly like $i$ in the complex numbers, so $q^n = \cos n\alpha + \sin n\alpha\,u$. The layers have $\alpha = 0°, 36°, 60°, 72°, 90°, 108°, 120°, 144°, 180°$, which give orders $1, 10, 6, 5, 4, 10, 3, 5, 2$.
:::

::: hint h5-5
If $q\,i\,\bar q = q'\,i\,\bar q'$, multiply on the left by $\bar q$ and on the right by $q$: $i = r\,i\,\bar r$ with $r = \bar q q'$. So $ri = ir$. Write $r = a + bi + cj + dk$ and compare $ri$ with $ir$: the $j$ and $k$ parts force $c = d = 0$. So $r = a + bi$ with $a^2 + b^2 = 1$, which is $\cos t + i\sin t$.
:::

## Chapter 6 · The Tesseract and Its Siblings

::: hint h6-1
$(2 + x)^5 = 32 + 80x + 80x^2 + 40x^3 + 10x^4 + x^5$. Then $32 - 80 + 80 - 40 + 10 = 2$. The 5-cube's surface is a 4-sphere, and like the ordinary sphere it gives 2.
:::

::: hint h6-2
The distance between $e_i$ and $\pm e_j$ ($j \ne i$) is $\sqrt2$, and between $e_i$ and $-e_i$ it is 2. So each corner has 6 neighbours, giving $8 \cdot 6 / 2 = 24$ edges. A triangle uses three different axes: 4 choices of axes, times $2^3$ signs, makes 32. A cell uses all four axes, one sign each: $2^4 = 16$.
:::

::: hint h6-3
The six corners are the ways of placing two $+1$'s and two $-1$'s. Two of them differ in either two coordinates (distance $\sqrt{8}$) or all four (distance 4, opposite corners). Each corner has four neighbours at $\sqrt8$ and one opposite: that's an octahedron.
:::

::: hint h6-4
The face opposite a corner $v$ has outward normal pointing along $-v$. The angle between the normals $-(1,1,1)$ and $-(1,-1,-1)$ has cosine $\frac{1 - 1 - 1}{3} = -\frac13$. The angle between the faces is $180°$ minus the angle between their outward normals, which is $\arccos\frac13$.
:::

::: hint h6-5
The neighbours are $\tfrac12(1 \pm i \pm j \pm k)$. Subtract the common $\tfrac12$ real part and they are $\tfrac12(\pm1, \pm1, \pm1)$ in the $i, j, k$ directions: the corners of a cube. A cube has 6 faces, and each face corresponds to one octahedral cell around the corner. Check: 24 cells with 6 corners each give $144 = 24 \times 6$ incidences.
:::

## Chapter 7 · Lattices and Root Systems

::: hint h7-1
With coins of radius $r$, the hexagon around each coin (half-way to each neighbour) has inradius $r$, so its area is $2\sqrt3\,r^2$. The coin fills $\pi r^2 / (2\sqrt3\,r^2) = \pi/(2\sqrt3) \approx 0.9069$ of it.
:::

::: hint h7-2
$(1,1,0) - (1,0,1) = (0,1,-1)$, of length $\sqrt2$: touching. $(1,1,0) - (-1,1,0) = (2,0,0)$, of length 2: not touching. Each neighbour touches the 4 neighbours that share exactly one nonzero coordinate with it in the same position and sign. The twelve centres are the corners of a cuboctahedron.
:::

::: hint h7-3
$\alpha\cdot\beta = 1 \cdot \sqrt3 \cdot \cos150° = -\tfrac32$. Then $2\frac{\beta\cdot\alpha}{\alpha\cdot\alpha} = -3$ and $2\frac{\alpha\cdot\beta}{\beta\cdot\beta} = -1$. Their product is $3 = 4 \cdot \tfrac34 = 4\cos^2 150°$.
:::

::: hint h7-4
$\sum c_i^2 = 9 + 3(4 + 1) = 24$. The lines: three from the centre to a 2 ($3 \cdot 6 = 18$) and three from a 2 to a 1 ($3 \cdot 2 = 6$), total 24. So $2 \cdot 24 - 2 \cdot 24 = 0$.
:::

::: hint h7-5
Take a dividing wall so that $e_i - e_j$ is positive exactly when $i < j$ (for example, use the direction $(n, n-1, \dots, 0)$). Then $e_i - e_j = (e_i - e_{i+1}) + (e_{i+1} - e_{i+2}) + \dots + (e_{j-1} - e_j)$. A consecutive difference can't be split into two positive roots, so those are the simple ones. There are $(n+1)n$ ordered pairs $i \ne j$.
:::

## Chapter 8 · E8

::: hint h8-1
Choose the first seven signs freely, in $2^7 = 128$ ways. The eighth sign is then forced, to make the number of minus signs even.
:::

::: hint h8-2
The sum is $(1, 1, 1, 1, 1, 1, 0, 0)$: whole numbers adding up to 6, which is even, so it is in $D_8 \subset E_8$. Its squared length is 6, so it is not a root (roots have squared length 2).
:::

::: hint h8-3
For lattice vectors in $E_8$, $x \cdot \alpha$ is a whole number. Since $|x| = |\alpha| = \sqrt2$, we have $|x\cdot\alpha| \le 2$, with equality only when $x = \pm\alpha$. So otherwise $x \cdot \alpha \in \{-1, 0, 1\}$, which means angles of $120°$, $90°$ or $60°$.
:::

::: hint h8-4
For example, the 6 has neighbours 5, 4 and 3, and $5 + 4 + 3 = 12 = 2 \times 6$. The end 2′ has the single neighbour 4, and $4 = 2 \times 2$. Squares: $1 + 4 + 9 + 16 + 25 + 36 + 16 + 4 + 9 = 120$.
:::

::: hint h8-5
$\left(\tfrac{\sqrt2}{2}\right)^8 = \tfrac{1}{16}$, so each ball has volume $\frac{\pi^4}{24 \cdot 16} = \frac{\pi^4}{384}$. With one ball per unit volume, that is the density. $D_8$ has the same balls but one per 2 units of volume, so half the density.
:::
