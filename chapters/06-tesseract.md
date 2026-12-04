---
number: 6
slug: ch06
title: The Tesseract and Its Siblings
subtitle: the six regular solids of four dimensions
---

::: scene
On a napkin, Theo draws a dot, then a line, then a square, then a cube in perspective, then stops with the pen hovering. Mira takes it out of his hand. Scooby turns to a fresh page.
:::

## I · Climbing the ladder

**Mira:** I know what comes next, the hypercube, but I don't know how to draw it. How do you even *make* a four-dimensional shape?

**Theo:** The same way you made the others. How do you get a segment from a point?

**Mira:** Drag the point a fixed distance in a new direction. The point leaves a trail, and the trail is the segment. Drag the segment in a second, perpendicular direction and it sweeps out a square. Drag the square in a third direction: a cube. So drag the cube in a *fourth* direction, perpendicular to all three, and you get the four-dimensional cube: the **tesseract**.

**Sam:** "Perpendicular to all three." There's no such direction.

**Theo:** Not in the room, no. But in coordinates there's no difficulty at all. A point of space is three numbers $(x, y, z)$. A point of four-dimensional space is four numbers $(x, y, z, w)$, and "the $w$ direction" just means changing the fourth number. Distances work by the same Pythagoras rule: $\sqrt{x^2 + y^2 + z^2 + w^2}$. Everything we do will be done with numbers. Pictures will only be shadows.

**Mira:** Then I can count the tesseract's parts without seeing it. When you drag a shape, every piece of it appears twice, at the start and at the end, and every piece also sweeps out a new piece one dimension higher. Corners: the cube's 8, twice: 16. Edges: the cube's 12 edges twice, plus one new edge swept by each of the 8 corners: $24 + 8 = 32$. Squares: 6 twice, plus one swept by each of the 12 edges: $12 + 12 = 24$. Cubes: the original and the final one, plus one swept by each of the 6 squares: $2 + 6 = 8$. And one tesseract.

**Theo:** Let me show you a shortcut. Expand $(2 + x)^4$.

**Mira:** $16 + 32x + 24x^2 + 8x^3 + x^4$. The same numbers! And $(2 + x)^3 = 8 + 12x + 6x^2 + x^3$: the cube's corners, edges, squares and the cube itself.

::: figure ch06-ladder.svg
From a point to a tesseract, by dragging each shape in a new direction. Under each shape: the number of corners, edges, squares, cubes and so on. These are the coefficients of $(2 + x)^n$. The tesseract is drawn by a projection described in Part IV.
:::

**Scooby:** Here's why the binomial pattern appears. Dragging doubles every old piece (the start and the end copies) and adds a new piece one dimension higher for each old piece (its trail). "Double, and shift up by one" is exactly what multiplying by $(2 + x)$ does to a polynomial. So the $n$-dimensional cube is $(2 + x)^n$. The fourth dimension isn't mysterious here at all: it's one more turn of the same handle.

**Theo:** In coordinates, the tesseract is simple. Its corners are the 16 points $(\pm1, \pm1, \pm1, \pm1)$, and two corners are joined by an edge when they differ in exactly one coordinate.

**Mira:** Each corner can change any one of its 4 coordinates, so it has 4 edges. $16 \times 4 / 2 = 32$. It checks. And here's something from Chapter 2: for the cube, $8 - 12 + 6 = 2$. For the tesseract, corners minus edges plus squares minus cubes: $16 - 32 + 24 - 8 = 0$.

**Theo:** Zero. Keep that in mind; it will come up again.

## II · Shadows and slices

**Sam:** Counting is fine. But I still don't know what the thing *looks like*.

**Theo:** Neither does anyone, in the way you mean. But we can do what a flat creature living in a plane would do to understand a cube. What could such a creature see of a cube?

**Mira:** Its shadow on the plane, for one. Shine a light from just above the top face and the shadow is a small square (the far face) inside a big square (the near face), with the four corners joined. The four side faces look like squashed trapezoids, but they're real squares.

**Theo:** One dimension up: shine a four-dimensional light on the tesseract and let it cast a shadow into our space.

::: figure ch06-shadows.svg
Left: the shadow of a cube, seen from just beyond one face. A small square sits inside a big square, joined at the corners. Right: the shadow of a tesseract in our space. A small cube sits inside a big cube, joined at the corners. The six squashed shapes between them are the other six cubes, distorted by perspective.
:::

**Mira:** A cube inside a cube, with corners joined. The inner cube is the far cell, the outer one is the near cell, and the six lopsided boxes in between are the other six cubic cells. Eight cubes in all, just as I counted.

**Theo:** The other thing a flat creature could do is watch a cube pass *through* its plane, and see the slices. Push the cube through corner-first: along the long diagonal.

**Mira:** First a single point, the first corner. Then a tiny triangle, growing. When the slice reaches the next three corners, it's a big triangle. Past them, the triangle's corners get cut off and it becomes a hexagon, which is regular exactly in the middle. Then it all happens backwards: triangle, point, gone.

**Theo:** Now let the tesseract pass through *our* space, corner-first.

::: figure ch06-slices.svg
Top: slicing a cube by planes perpendicular to its long diagonal, $x + y + z = $ constant. Bottom: slicing a tesseract by three-dimensional "planes" perpendicular to its long diagonal, $x + y + z + w = $ constant. Each slice of the tesseract is a solid in our space. A tetrahedron grows, has its corners cut off, and becomes an octahedron in the middle.
:::

**Mira:** The sums of coordinates go $-4, -2, 0, 2, 4$, with 1, 4, 6, 4, 1 corners at each. (Pascal's triangle again!) Start at $-4$: one corner. Just past it, a small tetrahedron, because that corner has four edges. At $-2$ the slice hits four corners: a full tetrahedron. Past that, cut corners. At 0, the six corners with two $+1$'s and two $-1$'s: an octahedron, exactly in the middle.

**Scooby:** This is the basic method for seeing anything in higher dimensions: look at what you can see one dimension down, either a shadow or a slice, and let the familiar case tell you how to read the unfamiliar one. A creature in a plane can't see a cube, but squares inside squares and growing triangles are perfectly good clues. A cube inside a cube, or a tetrahedron that grows into an octahedron, are our clues for a tesseract.

**Theo:** One last strangeness. How do you rotate something in space?

**Mira:** You pick an axis, and everything turns around it.

**Theo:** What does the rotation actually move?

**Mira:** The axis stays put. Everything in the plane perpendicular to the axis turns within that plane. So really a rotation turns a *plane*, and in three dimensions that plane happens to leave exactly one direction over, which is the axis.

**Theo:** In four dimensions, if you turn the $x$–$w$ plane, what's left over?

**Mira:** Two directions, $y$ and $z$. So a whole plane stays fixed, not a line. In four dimensions you rotate *in a plane*, about a plane. And you could turn two perpendicular planes at once, the $x$–$y$ plane and the $z$–$w$ plane, so that nothing stays still except the centre.

**Theo:** Exactly. Multiplying all quaternions on the left by one fixed unit quaternion, from Chapter 5, is a rotation of that double kind. Here's a tesseract turning in the $x$–$w$ plane.

::: widget rotate4d
:::

**Mira:** It looks like it's turning itself inside out. The inner cube swells into the outer one while the outer one shrinks inward.

**Theo:** Because the $x$–$w$ turn moves parts of the shape towards our four-dimensional light and parts away from it. The shape is rigid; its shadow is what looks rubbery.

## III · How many regular solids?

**Theo:** In Chapter 1 we found exactly five regular solids in three dimensions. What should "regular" mean in four?

**Mira:** By analogy. In three dimensions the faces are identical regular polygons, with the same number meeting at each corner. So in four dimensions, the *cells*, the three-dimensional pieces, should be identical Platonic solids, with the same number fitting around each edge. And the whole thing has no dents.

**Theo:** Then imitate Chapter 1's argument. In three dimensions, the face angles at a corner had to add up to less than 360°. What's the four-dimensional version?

**Mira:** Around a corner of a solid the faces meet at angles… Around an *edge* of a four-dimensional shape, the cells meet like pages of a book around its spine. Look at them in the plane perpendicular to the edge: each cell occupies a wedge, whose angle is the angle between two faces of that cell: its **dihedral angle**. The wedges must add up to less than 360°, or the cells would lie flat in three dimensions instead of closing up in the fourth. And there must be at least 3 cells, as before.

**Theo:** The dihedral angles of the five Platonic solids are about $70.5°$ for the tetrahedron, $90°$ for the cube, $109.5°$ for the octahedron, $116.6°$ for the dodecahedron and $138.2°$ for the icosahedron. Run the test.

::: figure ch06-edge-rule.svg
How many identical cells can fit around an edge in four dimensions? Their dihedral angles must add up to less than 360°. Coloured bars pass the test, grey bars fail it. Exactly six combinations survive, and each is a real four-dimensional regular solid.
:::

**Mira:** Tetrahedra: 3 make 212°, 4 make 282°, 5 make 353°, all fine; 6 make 423°, too many. Cubes: 3 make 270°, fine; 4 make 360° exactly, which is flat: that's just ordinary space filled with cubes. Octahedra: 3 make 328°, fine. Dodecahedra: 3 make 350°, just barely. Icosahedra: 3 make 414°, too many. That's $3 + 1 + 1 + 1 = 6$ possibilities.

**Sam:** Possibilities. Last time I had to remind you that "possible" isn't "exists".

**Mira:** I remember. We need coordinates for all six.

**Theo:** And all six exist. Here they are, with their counts. The computer built each one from coordinates and counted its corners, edges, faces and cells.

| name | cells | per edge | corners $V$ | edges $E$ | faces $F$ | cells $C$ | $V - E + F - C$ |
|---|---|---|---|---|---|---|---|
| 5-cell | tetrahedra | 3 | 5 | 10 | 10 | 5 | 0 |
| tesseract | cubes | 3 | 16 | 32 | 24 | 8 | 0 |
| 16-cell | tetrahedra | 4 | 8 | 24 | 32 | 16 | 0 |
| 24-cell | octahedra | 3 | 24 | 96 | 96 | 24 | 0 |
| 120-cell | dodecahedra | 3 | 600 | 1200 | 720 | 120 | 0 |
| 600-cell | tetrahedra | 5 | 120 | 720 | 1200 | 600 | 0 |

::: note Checked by computer
The first four were built from their coordinates and all their pieces found by computer. The 600-cell's corners are the 120 quaternions of Chapter 5: its edges, triangles and tetrahedra were found as groups of mutually nearest corners. The 120-cell was built as its dual, with a corner at the centre of each of the 600-cell's tetrahedra. Its 720 faces and 120 cells come from duality.
:::

**Mira:** $V - E + F - C = 0$, every time. Just as $V - E + F = 2$ was in three dimensions.

**Theo:** It's the same theorem, one dimension up. The surface of a four-dimensional solid is a 3-sphere, and the alternating count for a 3-sphere is 0.

**Mira:** And there are duals again. Swap corners and cells: the tesseract (16 corners, 8 cells) and the 16-cell (8 corners, 16 cells). The 120-cell and the 600-cell. The 5-cell is its own dual, like the tetrahedron. And the 24-cell, with 24 corners and 24 cells, is its own dual too. But there's no 3D solid it corresponds to.

**Theo:** That's what makes the 24-cell special. Every other regular solid in four dimensions has a cousin in three: the 5-cell is the tetrahedron's, the tesseract the cube's, the 16-cell the octahedron's, the 120-cell the dodecahedron's, the 600-cell the icosahedron's. The 24-cell has no cousin. Four dimensions has one more regular solid than three.

**Sam:** So in five dimensions there are even more?

**Theo:** That's the surprise. In five dimensions, and every dimension above, there are exactly three: the simplex (cousin of the tetrahedron), the cube and the cross-polytope (cousin of the octahedron). The same angle test does it: in high dimensions the angles get too big for anything else to close up. Four dimensions is the richest of all.

::: note Taken on trust
The classification of regular polytopes in every dimension: Ludwig Schläfli, around 1852. In dimensions 5 and up, the edge test run on the four-dimensional cells leaves only the three families.
:::

**Scooby:** So the whole classification is one idea, used twice. In 3D: polygons around a corner must leave a gap, giving five solids. In 4D: solids around an edge must leave a gap, giving six. The numbers that decide it are just angles, the angles of the pieces you're trying to fit together. And the dimension we can't see turns out to be the *most* generous one: it has the extra solid, the 24-cell, that nothing else has.

## IV · Solids made of quaternions

**Theo:** Now the payoff from Chapter 5. Where have you seen the number 24?

**Mira:** The Hurwitz units: $\pm1, \pm i, \pm j, \pm k$ and $\tfrac12(\pm1 \pm i \pm j \pm k)$. The binary tetrahedral group, 24 unit quaternions.

**Theo:** Those 24 points of four-dimensional space are exactly the corners of the 24-cell. And the 120 quaternions of the binary icosahedral group are exactly the corners of the 600-cell.

**Mira:** That's what you promised last chapter: the 120 points with 12 nearest neighbours each, arranged as an icosahedron. Join each to its 12 neighbours and you get the 600-cell's 720 edges. And the 24-cell: what are a Hurwitz unit's nearest neighbours?

**Theo:** Try the unit 1.

**Mira:** The distance from 1 to $\tfrac12(1 \pm i \pm j \pm k)$ is $\sqrt{\tfrac14 + \tfrac14 + \tfrac14 + \tfrac14} = 1$. There are 8 of those, with all sign choices for $i$, $j$, $k$. The distance from 1 to $i$ is $\sqrt2$, which is further. So 8 nearest neighbours, at the corners of a little cube. $24 \times 8 / 2 = 96$ edges. Matches the table.

**Sam:** How do you draw a 600-cell? Your cube-inside-a-cube trick will be hopeless with 120 corners.

**Theo:** It is. Instead we choose a very special flat window to look through. The 600-cell has a symmetry of order 30: a combined rotation that brings it back to itself after 30 steps, and not before. There's a plane in four-dimensional space that this symmetry simply spins, by $\frac{1}{30}$ of a turn each time. Project the 600-cell onto that plane, and its 30-fold symmetry becomes a visible 30-fold rotation of the picture.

::: figure ch06-600-120.svg
The 600-cell (left) and the 120-cell (right), projected onto the plane in which a symmetry of order 30 acts as a rotation by $12°$. The 600-cell's 120 corners fall into exactly four rings of 30, and its 720 edges are drawn in blue. The 120-cell's 600 corners and 1200 edges are drawn in purple. Both pictures were computed from the quaternion coordinates.
:::

**Mira:** Four rings of 30. $4 \times 30 = 120$. It looks like a rose window.

**Theo:** That special plane is called a **Coxeter plane**, after Donald Coxeter, who spent much of the twentieth century on these shapes. Every highly symmetric object has one. Here's the 24-cell seen the same way: its symmetry of order 12 makes two rings of 12.

::: figure ch06-24cell.svg
The 24-cell, projected onto its Coxeter plane, in which a symmetry of order 12 acts as a rotation by $30°$. Its 24 corners, the Hurwitz units of Chapter 5, form two rings of 12. All 96 edges are drawn.
:::

::: note A simplification
How the special plane is found: the symmetry of order 30 is a product of four mirror reflections (the "Coxeter element"). We find the plane it rotates by averaging, which picks out the part of a vector that turns by exactly $12°$ at each step. This chapter's script does exactly that, and checks that the 120 corners land in four rings of 30.
:::

**Sam:** Fine, it's pretty. What's it for?

**Theo:** Two things, both coming up. The 24-cell's corners are also the shortest vectors of the best way known to pack oranges in four dimensions: each orange touches 24 others. That's Chapter 7. And the 600-cell's symmetry group, with its 30-fold rotation, is the shadow of something much bigger. Take *two* 600-cells, one scaled up by the golden ratio, and put them together the right way: you get the 240 points of E8. The rings of 30 will reappear there, and there will be eight of them.

**Scooby:** Let's line up the thread. A die gave 60 rotations. Doubling them gave 120 quaternions. Those quaternions turn out to be the corners of a four-dimensional regular solid, the 600-cell, and the smaller group of 24 gives the 24-cell. We never had to *imagine* four dimensions. We computed with four numbers at a time, and looked at the answers through shadows, slices and one well-chosen window.

**Mira:** I came in thinking the fourth dimension was a science-fiction idea.

**Theo:** It's just four numbers. The science fiction is how much is hiding in them.

::: found
- The **$n$-dimensional cube** is built by dragging an $(n-1)$-cube in a new direction. Its pieces are counted by $(2 + x)^n$. The **tesseract**: 16 corners $(\pm1, \pm1, \pm1, \pm1)$, 32 edges, 24 squares, 8 cubes.
- Higher-dimensional shapes can be studied through **shadows** (projections: the tesseract's is a cube inside a cube) and **slices** (corner-first, the tesseract's slices grow from a tetrahedron to an octahedron).
- In four dimensions a rotation turns a **plane** and fixes another plane. Two perpendicular planes can turn at once.
- A **regular 4-polytope** has identical regular cells, the same number around each edge. The cells' **dihedral angles** around an edge must add up to less than 360°. Exactly **six** exist: the 5-cell, tesseract, 16-cell, 24-cell, 120-cell and 600-cell. For all of them $V - E + F - C = 0$. In dimensions 5 and up there are only three.
- The **24-cell** (no 3D cousin, self-dual) has the 24 Hurwitz units as corners. The **600-cell** has the 120 icosians of Chapter 5. The **120-cell** is its dual.
- A **Coxeter plane** shows a polytope's highest rotational symmetry. The 600-cell's corners fall into 4 rings of 30, and the 24-cell's into 2 rings of 12.
:::

## Try it yourself

1. **Warm-up.** Use $(2 + x)^5$ to count the corners, edges, squares, cubes and tesseracts of the 5-dimensional cube. Check that the alternating sum of all of them except the 5-cube itself is 2. [Hint](hints.html#h6-1)
2. **The 16-cell.** Its corners are the 8 points $\pm e_1, \dots, \pm e_4$ (one coordinate $\pm1$, the rest 0). Show that each corner is joined to every other corner except its opposite. Count the edges, the triangles and the tetrahedral cells. [Hint](hints.html#h6-2)
3. **The middle slice.** Show that the six corners of the tesseract with $x + y + z + w = 0$ form a regular octahedron: find the distances between them. [Hint](hints.html#h6-3)
4. **A dihedral angle.** Using the tetrahedron with corners $(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)$, show that the angle between two faces is $\arccos\tfrac13 \approx 70.53°$. [Hint](hints.html#h6-4)
5. **Stretch: around a corner of the 24-cell.** Show that the 8 nearest neighbours of the corner 1 in the 24-cell form a cube. Then find how many octahedral cells meet at each corner, using $24 \times (\text{cells per corner}) = 24 \times 6$. [Hint](hints.html#h6-5)

## Where this leads

The 24-cell's corners did double duty: corners of a regular solid, and the shortest arrows of a perfectly regular grid of points in four dimensions. Chapter 7 follows that second idea. How tightly can you pack equal spheres, in two dimensions, in three, in four, in eight? How many spheres can touch one sphere? The answers lead to **lattices**, infinite crystal-like grids of points, and to **root systems**: finite sets of arrows so symmetric that every mirror between two of them maps the whole set to itself. Their complete classification, the A–D–E list, ends with a family of exceptions. The last and largest of them is E8.
