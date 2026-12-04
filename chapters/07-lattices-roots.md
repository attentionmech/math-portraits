---
number: 7
slug: ch07
title: Lattices and Root Systems
subtitle: packing oranges in any dimension
---

::: scene
The greengrocer next to the café has stacked oranges into a neat pyramid. Sam takes one from the top, inspects it, and puts it back. Mira counts how many oranges the top one is touching. Scooby draws the pyramid.
:::

## I · Coins and oranges

**Theo:** A question that sounds like it belongs in a shop: what's the tightest way to pack equal balls? Start with coins on a table, which is the two-dimensional version.

**Mira:** You could put them in a square grid, each coin touching four others. But there are gaps in the corners. Shift every second row by half a coin and the rows nestle into each other: each coin touches six.

**Theo:** Could a coin touch seven?

**Mira:** Take a coin and two neighbours that touch it and each other. Their three centres are all one diameter apart, so they form an equilateral triangle, with a 60° angle at the middle coin. Each touching neighbour uses up at least 60° of the full turn around it. $360/60 = 6$. Seven won't fit, and six fit perfectly.

**Theo:** The hexagonal arrangement covers about 90.7% of the table; the square grid about 78.5%. Nothing does better than the hexagonal one. Now the oranges.

::: figure ch07-circles.svg
Two ways to pack coins. In the square packing each coin (red) touches 4 others (gold), and the coins cover $\pi/4 \approx 78.5\%$ of the plane. In the hexagonal packing each touches 6, and the coins cover $\pi/(2\sqrt3) \approx 90.7\%$, the best possible.
:::

**Mira:** The greengrocer does the hexagonal pattern for the bottom layer, then puts the next layer into the dips of the first, and so on. The top orange sits on three below it. An orange in the middle of the pile touches six in its own layer, three above and three below: twelve.

**Sam:** Twelve neighbours, but they don't fit snugly. There's wiggle room between them. Maybe with some shoving a thirteenth fits.

**Theo:** You're in good company. Isaac Newton said 12 and David Gregory said 13, in 1694. Each neighbour does leave a little room, and there's an awkward amount of it, nearly enough for one more. Newton was right, but the proof only came in 1953. And the greengrocer's stacking, which fills about 74% of space, was conjectured to be the densest by Kepler in 1611. It took until 1998 for Thomas Hales to prove it, with a huge computer-assisted proof, and until 2014 for the proof to be checked completely by computer.

::: figure ch07-twelve.svg
Twelve spheres around one, as in a stack of oranges. Their centres are the twelve points $(\pm1, \pm1, 0)$, $(\pm1, 0, \pm1)$, $(0, \pm1, \pm1)$, each at distance $\sqrt2$ from the centre. The front spheres are drawn see-through.
:::

::: note Toolbox · kissing number
The **kissing number** in $n$ dimensions is the largest number of equal balls that can touch one more ball of the same size without overlapping. It is 2 in one dimension, 6 in two, 12 in three.
:::

## II · Lattices

**Theo:** The coin and orange arrangements are both **lattices**: start at one point and repeat a few fixed steps, forwards and backwards, every possible way. The square grid has steps $(1, 0)$ and $(0, 1)$, so its points are all the pairs of whole numbers. Can you write the orange stack the same way?

**Mira:** The centres I wrote down were $(\pm1, \pm1, 0)$ and so on. Those all have whole-number coordinates. But not every whole-number point is an orange: $(1, 0, 0)$ is too close to the centre.

**Theo:** What do the centres have in common?

**Mira:** $(1, 1, 0)$, $(1, -1, 0)$, $(0, 1, 1)$… The sum of the coordinates is always even: 2, 0, 2. And $(1, 0, 0)$ has an odd sum. So the oranges are the whole-number points with an *even* coordinate sum! The closest ones to $(0, 0, 0)$ are the ones with two coordinates $\pm1$ and one coordinate 0, at distance $\sqrt2$. There are 3 ways to choose the zero position and 4 sign choices, so 12.

**Theo:** That lattice is called $D_3$. And the recipe works in any dimension: $D_n$ is the set of whole-number points in $n$ dimensions with an even coordinate sum. How many nearest neighbours?

**Mira:** Two nonzero coordinates, each $\pm1$, the rest 0. $\binom{n}{2}$ choices of position, times 4 signs: $2n(n-1)$. For $n = 4$ that's 24. And those 24 points, $(\pm1, \pm1, 0, 0)$ in all positions… that's the 24-cell again!

**Theo:** It is: a different-looking set of 24 points, but the same shape, turned and scaled. The 24-cell from Chapter 6 is the "kissing configuration" of the best four-dimensional packing. Here is what's known about kissing numbers.

| dimension | 1 | 2 | 3 | 4 | 5 | 8 | 24 |
|---|---|---|---|---|---|---|---|
| kissing number | 2 | 6 | 12 | 24 | 40 to 44 | 240 | 196 560 |
| best arrangement | segment | hexagon | $D_3$ | $D_4$ (24-cell) | unknown | $E_8$ | Leech lattice |
| proved in | ancient | ancient | 1953 | 2003 | open | 1979 | 1979 |

**Mira:** Five dimensions isn't even known? The answer is somewhere between 40 and 44 and nobody knows which?

**Theo:** Nobody knows. But dimensions 8 and 24 are completely solved, because something special happens there. Eight is the subject of the next chapter. Here's a hint of it.

::: note Checked by computer
For $D_n$, the point $(\tfrac12, \tfrac12, \dots, \tfrac12)$ is a hole in the packing, at distance $\sqrt{n/4}$ from the nearest lattice points. The spheres have radius $\sqrt2/2$, half the shortest distance. In dimension 8 the hole is at distance $\sqrt2$, a full sphere-diameter: there's room to drop a whole new sphere into every hole.
:::

**Scooby:** So a lattice is just a crystal: a pattern made by repeating a few steps forever. The packings we want are lattices whose shortest steps are as numerous as possible, because each shortest step is a neighbour that touches you. And there's a surprise brewing: as the dimension grows, the gaps between spheres grow too. By dimension 8 they're as big as the spheres themselves.

## III · Arrows that are their own mirrors

**Theo:** Look at the six shortest arrows of the hexagonal lattice. Pick one of them, say $\alpha$, and the mirror line at right angles to it. Reflect all six arrows in that mirror.

**Mira:** $\alpha$ flips to $-\alpha$. The two arrows at right angles… there aren't any, they're at 60° and 120°. The arrow at 60° goes to the one at 120°, and back. So all six land on arrows from the set. The set is its own mirror image, for each of its six mirrors.

**Theo:** Sets of arrows like that are the heart of this chapter. First, a formula for reflecting. To reflect $v$ in the mirror perpendicular to $\alpha$, which part of $v$ changes?

**Mira:** The part along $\alpha$ flips sign; the part along the mirror stays. The part along $\alpha$ is $\frac{v \cdot \alpha}{\alpha \cdot \alpha}\alpha$, the projection. Flipping it means subtracting it twice:
$$s_\alpha(v) = v - 2\,\frac{v \cdot \alpha}{\alpha \cdot \alpha}\,\alpha.$$

::: note Toolbox · dot product and reflection
The **dot product** of $v = (v_1, \dots, v_n)$ and $w$ is $v \cdot w = v_1w_1 + \dots + v_nw_n = |v|\,|w|\cos\theta$, where $\theta$ is the angle between them. The **reflection** in the mirror perpendicular to $\alpha$ is $s_\alpha(v) = v - 2\frac{v\cdot\alpha}{\alpha\cdot\alpha}\alpha$.
:::

**Theo:** Now the definition. A **root system** is a finite collection of nonzero arrows, the **roots**, with three properties. One: reflecting all of them in the mirror of any root gives the same collection. Two: the only multiples of a root that are roots are itself and its negative. Three, the crucial one: when you reflect a root $\beta$ in the mirror of $\alpha$, it moves by a *whole number* of $\alpha$'s. That is, $2\frac{\beta\cdot\alpha}{\alpha\cdot\alpha}$ is a whole number.

**Sam:** The third one looks arbitrary.

**Theo:** It comes from lattices. If the roots are the shortest arrows of a lattice and the mirrors are symmetries of the lattice, then reflecting a lattice point must give a lattice point, and the step it moves is a whole number of $\alpha$'s. Root systems are the symmetry skeletons of the most symmetric crystals.

**Mira:** Then the angles can't be just anything. Write $n_{\beta\alpha} = 2\frac{\beta\cdot\alpha}{\alpha\cdot\alpha}$ and $n_{\alpha\beta} = 2\frac{\alpha\cdot\beta}{\beta\cdot\beta}$. Multiply: $n_{\beta\alpha}\,n_{\alpha\beta} = 4\frac{(\alpha\cdot\beta)^2}{|\alpha|^2|\beta|^2} = 4\cos^2\theta$. That's a product of whole numbers, so it's a whole number, and it's at most 4. It equals 4 only if $\alpha$ and $\beta$ point the same or opposite ways. So $4\cos^2\theta$ is 0, 1, 2 or 3, and $\theta$ is $90°$, $60°$ or $120°$, $45°$ or $135°$, $30°$ or $150°$. Nothing else!

**Theo:** And with only those angles available, there are exactly four root systems in the plane.

::: figure ch07-rank2.svg
The four root systems in the plane. Dashed lines are the mirrors, one at right angles to each pair of opposite roots. Reflecting in any mirror carries the set of roots onto itself. The blue and red roots lie on one side of a chosen dividing line ("positive roots"). The two red ones are the **simple roots**, explained in Part IV.
:::

**Mira:** The square (4 roots, at 90°), the hexagon (6 roots, 60°), the square with its diagonals (8 roots in two lengths, 45°), and a twelve-pointed star (12 roots, lengths 1 and $\sqrt3$, 30°). And reflections in the mirrors make the symmetries of a square, a triangle, a square and a hexagon.

**Theo:** The group generated by the mirrors is called the **Weyl group**. For these four it has 4, 6, 8 and 12 elements. And the names are $A_1 \times A_1$, $A_2$, $B_2$ and $G_2$. The hexagon $A_2$ is the coin lattice's shortest arrows, and the twelve oranges around one form the root system $A_3$ (also called $D_3$).

**Scooby:** Here's the idea so far. A root system is a set of arrows that is perfectly balanced: hold a mirror at right angles to any arrow and the whole set reflects onto itself. One rule about whole numbers, borrowed from crystals, forces the angles between arrows to be 90°, 60°, 45° or 30°, and their lengths to differ by at most a factor of $\sqrt3$. That's already strong enough to leave only four possibilities in the plane.

## IV · Simple roots and diagrams

**Theo:** In higher dimensions there are far more roots: we'll meet a system with 240. Listing them all is hopeless. So here's how to compress a root system into a small picture. Draw a line (in higher dimensions, a "wall") through the centre that doesn't contain any root. The roots on one side are called **positive**.

**Mira:** And half the roots are positive, since $-\alpha$ is on the other side from $\alpha$.

**Theo:** Among the positive roots, some can be written as a sum of two other positive roots, and some can't. Those that can't are the **simple roots**. In the hexagon, with the dividing line nearly vertical?

**Mira:** The positive roots are at 0°, 60° and 120°… wait, depends on the line. Say 0°, 60°, 120°. The one at 60° is the sum of the other two, since adding arrows at 0° and 120° gives the arrow at 60°. So the simple roots are at 0° and 120°. Two simple roots, at 120° to each other.

**Theo:** Three facts, which we'll take on trust. There are always exactly as many simple roots as dimensions. Every root is a whole-number combination of the simple roots, with all coefficients $\ge 0$ (positive roots) or all $\le 0$ (negative roots). And any two simple roots meet at an obtuse angle: $90°$, $120°$, $135°$ or $150°$.

::: note Taken on trust
These facts about simple roots are proved by a careful but elementary argument with the dividing wall, in any book on root systems. This chapter's script checks the second one for every system it builds.
:::

**Mira:** So the whole root system is determined by the simple roots, and the simple roots are determined by their angles.

**Theo:** So draw a dot for each simple root, and join two dots by 0, 1, 2 or 3 lines when their angle is $90°$, $120°$, $135°$ or $150°$. That's a **Dynkin diagram**. For $A_2$: two dots, one line. For $A_1 \times A_1$: two dots, no line.

::: widget roots2
:::

**Scooby:** This is the trick that makes the whole subject possible. A root system can have hundreds of arrows, but it's completely described by a handful of simple roots, and those are completely described by the angles between pairs of them. So a whole crystal of symmetry gets compressed into a doodle of dots and lines. And then, instead of classifying root systems, we can classify doodles.

## V · The classification

**Theo:** From now on, take all roots to have the same length; call such systems **simply laced**. We scale so that $|\alpha|^2 = 2$. Then simple roots at $120°$ have $\alpha_i \cdot \alpha_j = -1$ (a line in the diagram), and at $90°$ they have $\alpha_i \cdot \alpha_j = 0$ (no line). Which diagrams can actually occur?

**Mira:** I don't know where to start.

**Theo:** With something you know is true. The simple roots point in genuinely different directions, so no combination $v = \sum c_i \alpha_i$ (with not all $c_i$ zero) can be the zero arrow. Its length squared must be *positive*. Compute $|v|^2$.

**Mira:** $|v|^2 = v \cdot v = \sum_i c_i^2 (\alpha_i \cdot \alpha_i) + 2\sum_{i<j} c_i c_j (\alpha_i \cdot \alpha_j)$. The first part is $2\sum c_i^2$. In the second part, only joined pairs count, each with $-1$. So
$$|v|^2 = 2\sum_i c_i^2 - 2\sum_{\text{lines } ij} c_i c_j.$$
It must be positive for every choice of the $c$'s, as long as they aren't all zero.

**Theo:** Try a diagram that's a loop, say five dots in a ring, with every $c_i = 1$.

**Mira:** $2 \times 5 - 2 \times 5 = 0$. Zero! So a loop is impossible. Any loop. What about one dot with four lines coming out of it? Put 2 on the centre and 1 on each of the four ends: $2(4 + 1 + 1 + 1 + 1) - 2(2 + 2 + 2 + 2) = 16 - 16 = 0$. Also impossible.

**Theo:** And if a diagram contains a forbidden piece, it's forbidden too: just use the same $c$'s on that piece and zeros elsewhere. So what shapes are left?

**Mira:** No loops, so it's a tree. No dot with four or more lines. Theo, can there be two branch points?

**Theo:** No: two branch points joined by a chain give another zero-length combination. That one's Exercise 7.4's cousin; take it on trust. So the diagram is either a single chain, or a "T": a centre with three arms.

**Mira:** The chain is fine, for every length: that's $A_n$. Now the T-shapes. Count the arms by number of dots, *including* the centre in each arm, and call the counts $p \le q \le r$.

::: figure ch07-forbidden.svg
Diagrams that cannot be Dynkin diagrams. For each one, the numbers on the dots are weights $c_i$ for which $\sum c_i\alpha_i$ would have length zero, which is impossible for genuine simple roots. A loop; a dot with four branches; and three T-shapes with arms of 3, 3, 3 dots, of 2, 4, 4 dots and of 2, 3, 6 dots (counting the centre in each arm).
:::

**Theo:** Here are three more forbidden T's, with their zero-length weights. Arms of $3, 3, 3$, of $2, 4, 4$, and of $2, 3, 6$.

**Mira:** Then if every arm has at least 3 dots, the diagram contains the $(3,3,3)$ one: forbidden. So the shortest arm has $p = 2$. If the middle arm has 4 or more, it contains $(2, 4, 4)$: forbidden. So $q$ is 2 or 3. If $q = 2$, the third arm can be anything: those are the $D_n$. If $q = 3$, the long arm can't have 6 or more dots, or it contains $(2, 3, 6)$. So $r$ is 3, 4 or 5.

**Theo:** Name them.

**Mira:** Arms $(2, 3, 3)$, $(2, 3, 4)$, $(2, 3, 5)$. Six, seven and eight dots. Hang on. Arms of 2, 3 and 5…

::: figure ch07-dynkin.svg
The complete list of simply-laced Dynkin diagrams: the chains $A_n$, the forks $D_n$, and three exceptions $E_6$, $E_7$, $E_8$. Each was turned into a root system by computer: they have $n(n+1)$, $2n(n-1)$, 72, 126 and 240 roots.
:::

**Theo:** Say it.

**Mira:** The allowed T's are exactly the ones with $\frac1p + \frac1q + \frac1r > 1$. The forbidden ones, $(3, 3, 3)$, $(2, 4, 4)$ and $(2, 3, 6)$, are exactly where the sum equals 1. It's the *same inequality* as Chapter 1! There it picked out the rotation groups of the dihedra, the tetrahedron, the cube and the icosahedron: $(2, 2, n)$, $(2, 3, 3)$, $(2, 3, 4)$, $(2, 3, 5)$. Here it picks out $D$, $E_6$, $E_7$, $E_8$, with exactly the same triples.

**Theo:** The icosahedron's $(2, 3, 5)$ and $E_8$'s $(2, 3, 5)$. That was the promise in Chapter 1.

::: note Checked by computer
For every T with arms $2 \le p \le q \le r \le 8$, the script tests whether $|v|^2 > 0$ for all nonzero $v$ (by checking that certain determinants are positive). It is so exactly when $\frac1p + \frac1q + \frac1r > 1$. The key determinant equals $pqr\,(\frac1p + \frac1q + \frac1r - 1)$. For $E_8$ that is $30 \cdot \frac{1}{30} = 1$.
:::

**Sam:** You found that the diagrams can't be anything else. Do $E_6$, $E_7$, $E_8$ actually come from root systems?

**Theo:** They do: the script builds each one by starting from the simple roots and reflecting until nothing new appears. $E_6$ has 72 roots, $E_7$ has 126, and $E_8$ has 240. If you also allow two root lengths, the double and triple lines add four more families or exceptions: $B_n$, $C_n$, $F_4$ and $G_2$. That's the complete list, found by Wilhelm Killing and Élie Cartan around 1890, and drawn as diagrams by Eugene Dynkin in 1946.

**Scooby:** Look at what just happened. We asked a question about crystals, "which sets of arrows are their own mirror images?", and turned it into a question about doodles. Then a single test, "no combination can have length zero", killed every doodle except two infinite families and three exceptions. And the test boiled down to $\frac1p + \frac1q + \frac1r > 1$, the same arithmetic of "not running out of room" that decided the Platonic solids. Symmetry keeps running into the same small inequality.

**Sam:** And who needs root systems, outside this café?

**Theo:** Anyone who needs continuous symmetry. Every "smooth" symmetry group of the right kind (compact and simple, in the jargon), like the rotations of space or the symmetries physicists use for particles, has a root system, and the root system essentially determines it. The rotations of $n$-dimensional space give the $B$ and $D$ families. The symmetry behind the quark model is $A_2$, the hexagon: that's why diagrams of particles in physics books are full of hexagons. And there are five exceptional groups, $G_2$, $F_4$, $E_6$, $E_7$, $E_8$, which aren't part of any family. The biggest of them, $E_8$, is a 248-dimensional symmetry: 240 roots plus 8 more directions, one for each dimension.

**Mira:** 240. The same 240 as the kissing number in eight dimensions?

**Theo:** The same 240.

::: found
- **Packing:** coins pack best hexagonally (each touches 6, density $\approx 90.7\%$). Oranges pack best as the greengrocer stacks them (each touches 12, density $\approx 74\%$; Kepler 1611, Hales 1998). The **kissing numbers** are known in dimensions 1, 2, 3, 4, 8 and 24: $2, 6, 12, 24, 240, 196560$.
- A **lattice** is all whole-number combinations of a few steps. $D_n$ = whole-number points with even coordinate sum. Its shortest vectors are $\pm e_i \pm e_j$: $2n(n-1)$ of them. $D_3$ is the orange stack; the shortest vectors of $D_4$ form a 24-cell.
- A **root system** is a finite set of arrows, symmetric under the reflection $s_\alpha(v) = v - 2\frac{v\cdot\alpha}{\alpha\cdot\alpha}\alpha$ in each of its arrows, where $2\frac{\beta\cdot\alpha}{\alpha\cdot\alpha}$ is always a whole number. Angles between roots can only be $90°, 60°, 45°, 30°$ (or their supplements). In the plane: $A_1\times A_1$, $A_2$, $B_2$, $G_2$.
- **Simple roots:** after choosing a dividing wall, the positive roots that aren't sums of others. All roots are whole-number combinations of them, with all signs the same. The **Dynkin diagram** records the angles between simple roots.
- **ADE classification:** the simply-laced diagrams are $A_n$, $D_n$, $E_6$, $E_7$, $E_8$. The proof uses $|\sum c_i\alpha_i|^2 > 0$. A T-shape with arms $p, q, r$ is allowed exactly when $\frac1p + \frac1q + \frac1r > 1$, the same inequality as in Chapter 1. $E_8$ (arms 2, 3, 5) has 240 roots.
:::

## Try it yourself

1. **Warm-up.** Show that the hexagonal packing covers $\frac{\pi}{2\sqrt3}$ of the plane: find the area of the hexagon around each coin. [Hint](hints.html#h7-1)
2. **The orange stack.** In $D_3$, check that $(1, 1, 0)$ and $(1, 0, 1)$ are at distance $\sqrt2$ (so those oranges touch), and that $(1, 1, 0)$ and $(-1, 1, 0)$ are at distance 2 (so they don't). How many of the 12 neighbours does each neighbour touch? [Hint](hints.html#h7-2)
3. **Whole numbers in $G_2$.** Take a short root $\alpha$ of length 1 and a long root $\beta$ of length $\sqrt3$ at $150°$. Compute $2\frac{\beta\cdot\alpha}{\alpha\cdot\alpha}$ and $2\frac{\alpha\cdot\beta}{\beta\cdot\beta}$, and check that they are whole numbers with product $4\cos^2 150°$. [Hint](hints.html#h7-3)
4. **A forbidden T.** For the T with arms 3, 3, 3 and the weights in Figure 7.4 (3 at the centre, then 2 and 1 along each arm), compute $2\sum c_i^2 - 2\sum_{\text{lines}} c_ic_j$ and check it is 0. [Hint](hints.html#h7-4)
5. **Stretch: counting $A_n$.** The roots of $A_n$ are the vectors $e_i - e_j$ in $(n+1)$-dimensional space, for $i \ne j$. Show that $e_1 - e_2, e_2 - e_3, \dots, e_n - e_{n+1}$ are simple roots, that every positive root $e_i - e_j$ ($i < j$) is a sum of consecutive simple roots, and that there are $n(n+1)$ roots in all. [Hint](hints.html#h7-5)

## Where this leads

Everything is now in place for the last portrait. In eight dimensions the lattice $D_8$ has holes as large as its spheres. Fill them, and you get a lattice whose shortest vectors are exactly the 240 roots of $E_8$, and whose spheres each touch 240 others. In Chapter 8 we build it by hand, check its properties by computer, and look at its famous picture: the 240 roots projected onto a plane, in eight rings of 30. Then we tie the last thread. The binary icosahedral group from Chapter 5, the one with $(2, 3, 5)$ written into it, turns out to *contain* the $E_8$ diagram, by a correspondence discovered by John McKay in 1980. And in 2016 Maryna Viazovska proved that $E_8$ packs spheres more densely than anything else in eight dimensions.
