---
number: 2
slug: ch02
title: Surfaces
subtitle: the torus, the Möbius strip and the Klein bottle
---

::: scene
Mira is playing an old arcade game on her phone. A small triangular ship drifts off the right-hand edge of the screen and, without any fuss, drifts back in from the left. Scooby watches over her shoulder, notebook open as usual.
:::

## I · What shape is a video game?

**Theo:** Where does your ship live?

**Mira:** On the screen. A rectangle.

**Theo:** A rectangle has edges. Has your ship ever bumped into one?

**Mira:** No. It leaves on the right and comes back on the left, and the same with top and bottom. As far as the ship is concerned, there's no edge anywhere.

**Theo:** So the rectangle is the wrong answer. The ship's world is a rectangle *with instructions*: the right edge is the same place as the left edge, and the top is the same place as the bottom. What shape do you get if you actually carry out the instructions?

**Mira:** If the screen were made of rubber… glue the top edge to the bottom edge and I get a tube. The left and right edges have become the two circles at the ends of the tube. Then bend the tube round and glue those two circles together. A doughnut.

::: figure ch02-glue-steps.svg
Carrying out the gluing instructions. Arrows of the same colour must be matched up, pointing the same way. Gluing one pair of edges makes a tube, and gluing the other pair bends the tube into a doughnut, which mathematicians call a **torus**.
:::

**Sam:** Your screen is flat. A doughnut is curved. They can't be the same shape.

**Theo:** Good objection, and the answer depends on what you mean by "same". Suppose you're a creature living *inside* the screen, so you have no idea about the phone or the room. What can you find out about your world?

**Mira:** I can walk around and see where I end up. If I fly straight to the right, I come back to where I started. Same going up. If I fly at a slant, I loop around and around.

::: figure ch02-wraparound.svg
A straight path on the wrap-around screen (left) and the same path on the doughnut (right). The path crosses the gold edges three times and the coral edges once, so on the doughnut it winds three times around the tube while going once around the hole.
:::

**Theo:** Those are facts about how the world *connects*. They don't change if the world is stretched or bent, provided nothing is torn and nothing new is glued. The flat screen and the round doughnut connect up in exactly the same way. That kind of "sameness" is what **topology** studies. Distances and angles do differ between the two, and Sam's flatness will matter later in this chapter. But first, connections only.

**Scooby:** So there are two ways to describe a world. Geometry asks how far, and at what angle. Topology asks only what is connected to what: which ways you can walk, and where you end up. The ship can't tell the flat screen from the doughnut by walking around, so as far as topology is concerned they are the same place.

::: note Toolbox · same shape
Two shapes are **topologically the same** (the word is **homeomorphic**) if one can be deformed into the other by stretching and bending, with no tearing and no gluing. More precisely: there is a one-to-one correspondence between their points that is continuous in both directions, so nearby points stay nearby.
:::

**Mira:** That's the joke where a topologist can't tell a coffee cup from a doughnut, isn't it? You squash the cup part into the handle.

**Theo:** That's the one. The cup's handle is the doughnut's hole. Now let's be careful about what kind of object we're talking about. The screen-world has one important property: wherever the ship is, a small neighbourhood around it looks like a little piece of flat plane. Even on the edges?

**Mira:** At a point on the right edge, half of the little neighbourhood is on the right side of the screen and half is on the left, but they're glued, so together it's a whole disc. Fine. The corners are stranger. All four corners are the *same point*, because left = right and top = bottom. So a neighbourhood of the corner is made of four quarter-discs, one from each corner of the screen.

**Theo:** And four quarters make?

**Mira:** A whole disc. Four right angles, 360°. So the corner is a perfectly ordinary point, with no gap at all.

**Scooby:** The gluing instructions do all the work. On its own, the square has edges and corners. Once the edges are matched up, no point is special any more: wherever you stand, the area right around you is a small piece of flat floor. That's what it means to be a surface.

::: note Toolbox · surface
A **surface** is a space where every point has a small neighbourhood that looks like a piece of the plane: a little disc. A surface with no edge that doesn't go on forever is a **closed surface**. Sphere and torus are closed. A disc, a cylinder or a Möbius strip has a **boundary**: edge points, whose neighbourhoods look like half-discs.
:::

## II · A number you can't stretch away

**Sam:** Everyone says a doughnut isn't a sphere. Prove it. Maybe there's a clever way to squash a doughnut into a ball that nobody's thought of.

**Mira:** You can't fill in a hole by stretching.

**Sam:** That's a picture, not a proof. What *is* a hole, exactly?

**Theo:** Sam's right that we need more than pictures. The trick in mathematics is to find a number that you can calculate from the shape and that *doesn't change* when you stretch it. Then if two shapes give different numbers, they can't be the same. Do you know any number like that?

**Mira:** V − E + F! Every Platonic solid gave 2. And you said it had nothing to do with regularity, that it was really about the sphere.

**Theo:** Let's make that precise. Draw a **map** on a surface: some points (vertices), some lines between them (edges), cutting the surface into regions (faces), where each face is a disc, a patch with no holes in it. Count $V - E + F$. Now change the map. What can you do?

**Mira:** Add a new vertex in the middle of an edge. That splits the edge into two, so $V$ goes up by 1 and $E$ goes up by 1. No change to $V - E + F$. Or draw a new edge across a face, from one vertex to another. That splits the face in two: $E$ up 1, $F$ up 1. No change. Or put a vertex inside a face and join it to the boundary with one edge: $V$ up 1, $E$ up 1. No change.

**Theo:** So refining a map never changes the count. And any two maps on the same surface can be refined until they become the same map: lay one on top of the other and add vertices where their edges cross. So the number belongs to the surface, not to the map. It's called the **Euler characteristic**, written $\chi$, the Greek letter *chi*.

**Scooby:** Think of a balance sheet. Each way of refining a map raises two of the counts by one, and in $V - E + F$ those two counts carry opposite signs, so the balance never moves. Any two maps of the same surface can be refined until they agree, so they had the same balance all along. A number that nothing you're allowed to do can change is called an **invariant**. It's the tool for proving that two shapes are *not* the same.

::: note Taken on trust
That any two maps have a common refinement. For badly-behaved maps, with edges that wiggle across each other infinitely often, this needs real care. Topologists handle it, and the answer stays: $\chi$ depends only on the surface.
:::

**Theo:** And stretching doesn't change it either, since a stretched map is still a map with the same counts. So any surface topologically the same as a sphere has $\chi = 2$. Now the torus.

**Mira:** Easy. The screen is one square: 4 corners, 4 edges, 1 face. $4 - 4 + 1 = 1$. So $\chi(\text{torus}) = 1$.

**Sam:** Your 4 corners are all the same point.

**Mira:** Oh, of course, I just said that! So $V = 1$. And the 4 edges come in glued pairs, left with right and top with bottom, so really $E = 2$. That gives $1 - 2 + 1 = 0$.

**Theo:** Check it with a finer map, so you trust it.

**Mira:** Put a 3-by-4 grid on the screen. Inside the square there are 12 small squares. Vertices: a grid of $4 \times 5$ points, but the right column is the left column and the top row is the bottom row, so only $3 \times 4 = 12$ distinct vertices. Each vertex has one edge going right and one going up, so 24 edges. Faces: 12. $12 - 24 + 12 = 0$. Good. And a torus has $\chi = 0$, the sphere has $\chi = 2$, so Sam: a doughnut is *not* a sphere. Proved.

**Sam:** Fine. Now I've built something. Take a square slab, cut a square hole through the middle. A picture frame, all flat faces, a genuine polyhedron. Its $V - E + F$...

::: figure ch02-picture-frame.svg
A picture-frame polyhedron. Its top and bottom are each cut into four flat trapezoids so that every face is a disc. It has 16 corners, 32 edges and 16 faces, so $\chi = 0$: topologically it is a torus. The dots mark the corners: red outside, teal inside (see Part III).
:::

**Mira:** 16 corners, 8 on top and 8 underneath. Edges: around each corner... let me count by faces. Eight trapezoids with 4 edges each, eight wall rectangles with 4 edges each: $16 \times 4 = 64$, and each edge is shared by two faces, so 32. Faces 16. $16 - 32 + 16 = 0$. So Sam's frame is a torus. That makes sense: a frame is just a square doughnut.

**Theo:** Here's the last piece of this part. What happens to $\chi$ if you join two surfaces? Cut a small disc out of each and glue the two surfaces together along the two circles you've made, like joining two soap bubbles with a short tube.

**Mira:** Cutting out a disc is like removing one face from a map, so each surface loses 1. Gluing along a circle: if the circle on each side has, say, 5 vertices and 5 edges, then after gluing those 5 vertices and 5 edges are counted once instead of twice. $V$ drops by 5 and $E$ drops by 5, so no change. So $\chi(\text{joined}) = \chi(A) + \chi(B) - 2$.

**Theo:** Then a doughnut with two holes is…

**Mira:** Two tori joined: $0 + 0 - 2 = -2$. Three holes: $-4$. Each hole costs 2. So a surface with $g$ holes has $\chi = 2 - 2g$.

**Scooby:** So $\chi$ is a hole-counter in disguise. A sphere starts at 2, and every handle you add costs exactly 2, one for each disc you cut out to attach it. Know the holes and you know $\chi$. Know $\chi$ (for these surfaces) and you know the holes.

::: note Toolbox · Euler characteristic
For a map on a surface whose faces are all discs, $\chi = V - E + F$. It doesn't depend on the map, and it doesn't change under stretching. Sphere: 2. Torus: 0. A surface with $g$ holes: $2 - 2g$. Joining two surfaces: $\chi(A) + \chi(B) - 2$.
:::

## III · Where did the corners go?

**Theo:** Now let's come back to the second mystery from Chapter 1. The total corner gap of every Platonic solid was 720°. Try Sam's picture frame.

**Mira:** The outer corners each have three right angles, like a box, so 270° and a gap of 90°. There are 8 of those: $+720°$. The inner corners: the top face has a 270° angle there, because the hole cuts a notch out of it. Plus two right angles from the inner walls. That's 450°, which is *more* than 360°. So the gap is negative, −90°. The corner is a little saddle. Eight of those: $-720°$. So the total is 0.

**Theo:** For the solids, 720° with $\chi = 2$. For the frame, 0° with $\chi = 0$. Guess.

**Mira:** Total gap $= 360° \times \chi$?

**Theo:** Prove it. Here's a hint: you know the angles of every face, because a flat polygon with $n$ sides has angles adding up to $(n-2) \times 180°$.

**Mira:** Total gap = sum over corners of (360° minus the angles at that corner) $= 360°\,V$ minus *all* the face angles. And all the face angles together, grouped face by face, add up to the sum of $(n_f - 2) \times 180°$ over the faces $f$. That's $180° \times (\sum n_f) - 360°\,F$. And $\sum n_f$ counts each edge twice, so it's $2E$. So the total gap is
$$360°\,V - 360°\,E + 360°\,F = 360° \times (V - E + F).$$
Oh, that's lovely. It works for *any* polyhedron, regular or not, whatever its shape.

**Scooby:** The proof is pure bookkeeping. Each corner asks for 360°. The faces pay in angles, and a face's total payment depends only on how many sides it has, not on its shape or size. Compare what the corners ask for with what the faces pay, and the shortfall is 360° times $V - E + F$. All the lengths and angles cancel out. Only the counting survives.

**Theo:** That's **Descartes' theorem**, with a 17th-century date on it. Mira found it in four lines. Now the big question: what happens on a *smooth* surface, with no corners at all? Where does the 720° go?

**Mira:** It must be spread out. A cube has its gap in eight concentrated lumps. A ball is curved everywhere a little bit, so the gap is spread over the whole surface?

**Theo:** Exactly. That spread-out gap is called **curvature**. Here's how you'd measure it at one point without leaving the surface. Draw a small circle of radius $r$ around the point (all points at distance $r$, measured inside the surface) and measure its circumference.

**Mira:** On a flat plane I get $2\pi r$. On a ball, the circle is around a little cap, and the cap is bent over, so it's… shorter than $2\pi r$. Like a tablecloth draped over a ball: the cloth bunches up, there's more cloth than the ball needs.

**Theo:** And on a saddle, like the inside of a doughnut?

**Mira:** The surface ruffles up and down, so there's more room: the circle is *longer* than $2\pi r$. Negative curvature. Like Sam's inner corners.

::: note Toolbox · curvature
The **curvature** $K$ of a surface at a point measures how much a tiny circle's circumference falls short of $2\pi r$: positive on a ball, zero on a plane or a cylinder, negative on a saddle. (Precisely, the circumference is $2\pi r - \tfrac{\pi}{3} K r^3$ plus smaller terms.) A sphere of radius $\rho$ has $K = 1/\rho^2$ everywhere.
:::

**Theo:** Add up the curvature over the whole surface: curvature times area, summed over tiny patches. Measured as an angle, what would you predict for a ball?

**Mira:** 720°, if it really is the spread-out version of the cube's corners. Let me check. A sphere of radius $\rho$: curvature $1/\rho^2$ times area $4\pi\rho^2$ is $4\pi$. In degrees that's $4 \times 180° = 720°$. It works, and the radius cancels out!

**Theo:** That's the **Gauss–Bonnet theorem**: for any closed surface, total curvature $= 360° \times \chi$, or $2\pi\chi$ in radians. Whatever shape you bend the surface into, the total stays the same. Dent a ball inwards and you create negative curvature in the dent, but extra positive curvature appears around its rim to pay for it. And for the doughnut…

::: figure ch02-curvature.svg
Curvature on a doughnut. The outside (coral) curves like a ball, the inside (teal) curves like a saddle, and along the top and bottom circles (gold) the curvature is zero. Computed exactly, the coral part totals +720°, the teal part −720°, and the whole torus 0°, as Gauss–Bonnet requires for $\chi = 0$.
:::

**Mira:** …the outside is positive and the inside is negative, and they cancel exactly, because $\chi = 0$. And Sam's flat screen?

**Sam:** Curvature zero everywhere, because it's flat. Total zero. Also consistent.

**Mira:** And the corner of the screen had no gap, 4 × 90° = 360°. Everything fits. Hang on: Chapter 1's tiled sphere! 120 triangles, each with 6° extra in its angles, total 720°.

**Theo:** Same theorem. On a sphere of radius 1, the angle excess of a triangle (in radians) *is* its area, so the excesses must add up to the area of the whole sphere, $4\pi$, which is 720°.

**Scooby:** Here's the big picture. Curvature is *local*: you can detect it with a tiny circle around a single point. The total is *global*: it's fixed by the number of holes. You can push curvature around, bulging here and denting there, but you can't change the total without tearing the surface. Gauss–Bonnet is a bridge between what you can measure in a small patch and what the whole surface is.

**Sam:** Why should I care that a number stays fixed?

**Theo:** Because it forbids things. A map of the Earth printed on flat paper would need curvature zero everywhere, which would give a total of 0°, not 720°. So *every* flat map of the world distorts something, and no cleverness can avoid it. Or a stranger one: the wind can't blow everywhere on Earth at once. At every moment there is somewhere with no wind at all. That's because the sphere has $\chi \ne 0$. (A wind blowing everywhere *is* possible on a doughnut-shaped planet.)

::: note Taken on trust
The wind fact is the "hairy ball theorem", part of the Poincaré–Hopf theorem: on a closed surface, a smoothly varying wind that blows everywhere is possible exactly when $\chi = 0$.
:::

## IV · One side, one edge

**Theo:** So far every gluing has been *straight*: the arrows on the two edges pointed the same way. What if we glue the left edge to the right edge with a flip, so the top of one edge meets the bottom of the other?

**Mira:** A strip with a half-twist in it. The Möbius strip.

**Theo:** Imagine a flat creature living in the strip, like the ship in your game, shaped like the letter F, and send it once around along the middle.

::: figure ch02-mobius.svg
A Möbius strip, drawn from its formula. A flat creature shaped like F walks once around the dashed centre line and returns to where it started as its own mirror image (teal). On a Möbius strip, "clockwise" can't be agreed on consistently.
:::

**Mira:** At the gluing it's flipped top-to-bottom. So it comes home mirrored: an F written backwards. If it walks around again, it's flipped back.

**Sam:** It's just on the other side of the paper. Nothing mysterious.

**Theo:** Real paper has two faces and some thickness. Our surface is the strip itself, with no thickness. The creature lives *in* it, not on one face of it. There's no "other side" for it to be on. What has changed is its handedness: it left as a right-handed creature and came home left-handed.

**Mira:** I see the difference. On the torus, the ship can fly anywhere and it never comes back mirrored. On the Möbius strip, there's a loop that mirrors you.

**Theo:** That's exactly the definition. A surface is **orientable** if no loop reverses handedness, so you can agree everywhere on what "clockwise" means. Otherwise it's **non-orientable**. For a surface sitting in ordinary space that's the same as being two-sided or one-sided, which is why people say the Möbius strip "has only one side".

**Scooby:** Orientable means everyone living on the surface can agree on which way is clockwise. On a sphere or a torus, two people can carry clocks along any routes, meet up and compare, and the clocks always agree. On a Möbius strip there's a route that brings a clock back running backwards, so no global agreement is possible. "One-sided" is how that looks from outside. "No agreed clockwise" is how it feels from inside.

::: note Toolbox · orientable
A surface is **orientable** if there is no loop along which a little clock comes back running backwards. Sphere and torus are orientable. A Möbius strip is not. Any surface that contains a Möbius strip is non-orientable, and vice versa.
:::

**Mira:** And the Möbius strip has only one edge, too. In the square, the top edge and the bottom edge are free, but the twisted gluing joins the end of the top edge to the start of the bottom one, so they make one long loop.

**Theo:** Now be bold. Take the torus instructions, two pairs of edges, but put the twist in one of the pairs.

**Mira:** Top glued to bottom straight, left glued to right with a flip. If I glue top to bottom first I get a tube, as before. Then I have to glue the two end circles of the tube to each other… but *backwards*. To do that, one end has to come round and enter the tube from the *inside*.

**Theo:** Through the wall of the tube.

**Mira:** But surfaces aren't allowed to pass through themselves.

**Theo:** In three dimensions, there's no way round it. The result is the **Klein bottle**: a closed surface, no edge at all, and non-orientable. In our world you can only draw it passing through itself. In four dimensions it fits without any crossing.

::: figure ch02-klein-bottle.svg
A Klein bottle, squeezed into three dimensions. The neck passes through the side of the bottle and joins the base from the inside. In four dimensions the neck could step "around" the wall instead of through it, and the surface would not cross itself.
:::

::: note A simplification
How four dimensions help: think of the fourth coordinate as a colour. Paint the neck red where it passes through the wall, and the wall blue. Points with different colours are different points, so nothing actually collides. Chapter 6 is all about four dimensions.
:::

**Sam:** So what's $\chi$ of this bottle?

**Mira:** Same counting as the torus: all four corners become one point, two pairs of edges. $1 - 2 + 1 = 0$.

**Sam:** Then $\chi$ says the Klein bottle and the torus are the same. Your invariant just failed.

**Theo:** Did it fail?

**Mira:** No. If two shapes have *different* $\chi$, they're different. If they have the *same* $\chi$, we haven't learned anything. And here something else tells them apart: the torus is orientable and the Klein bottle isn't. Handedness can't change under stretching, so that's a second invariant.

**Scooby:** An invariant is a one-way test. Different answers prove two shapes are different. The same answer proves nothing. So mathematicians collect invariants until, together, they're strong enough to tell everything apart. For closed surfaces, it turns out that two are enough.

**Theo:** Last one: put a twist into *both* pairs.

**Mira:** Corners: let me follow them. They come out as two points this time, not one. Edges: 2. Face: 1. $\chi = 2 - 2 + 1 = 1$. That's a new number.

**Theo:** That's the **projective plane**: non-orientable, closed, with $\chi = 1$. It also has a beautiful description: a sphere where every point is glued to the opposite point. We'll meet it again.

::: figure ch02-gluing-gallery.svg
Six surfaces from one square. Edges with the same colour are glued so that their arrows match: one arrowhead for the coral pair, two for the gold pair. A dashed edge is left free and becomes boundary. In each picture, compare the arrow directions to see which pairs are twisted.
:::

::: widget wraparound
:::

## V · Every surface there is

**Theo:** Here's the answer to the question "what closed surfaces are there?", as complete as last chapter's list of rotation groups. Every closed surface is one of these:

- a sphere with $g$ handles attached, for $g = 0, 1, 2, \dots$: orientable, with $\chi = 2 - 2g$;
- a sphere with $k$ "crosscaps", for $k = 1, 2, 3, \dots$: non-orientable, with $\chi = 2 - k$. A crosscap means cutting out a disc and sewing in a Möbius strip along its edge.

**Mira:** So the projective plane is one crosscap, $\chi = 2 - 1 = 1$. The Klein bottle has $\chi = 0$ and is non-orientable, so it must be two crosscaps.

**Theo:** Right. It's two Möbius strips sewn together along their edges. And the moral is: **two pieces of information decide everything.** Is the surface orientable, and what is $\chi$? Two closed surfaces are the same if and only if they agree on both.

**Scooby:** So the whole zoo of closed surfaces is controlled by two dials. One is a switch: can everyone agree on clockwise, yes or no? The other is a number, $\chi$. Set both, and you've named the surface exactly. However crumpled or twisted a closed surface looks, it is one of these in disguise.

::: figure ch02-family.svg
The orientable closed surfaces: a sphere with $g$ handles has $\chi = 2 - 2g$. Every orientable closed surface is topologically one of these. The non-orientable ones form a second list, with $\chi = 1, 0, -1, -2, \dots$
:::

**Sam:** How does anyone prove that? There could be infinitely many weird surfaces nobody has drawn.

**Theo:** The proof has three steps. First, cut the surface into triangles. Second, unfold the triangles one by one into a single flat polygon with instructions for gluing its edges, just like our squares. Third, by cutting the polygon and regluing the pieces in a controlled way, simplify the instructions until they're in one of two standard forms. All the steps are honest, if a little fiddly. The first one is the deepest.

::: note Taken on trust
That every closed surface can be cut into triangles (Radó, 1925). Steps two and three are a pleasant afternoon with scissors and the gluing diagrams. Full proofs are in any introductory topology textbook.
:::

**Mira:** I like that this whole chapter came from my video game.

**Theo:** Then here's the version that's still being worked on. You're a creature in a three-dimensional world. You can't step outside it to look at its shape. Is it like an infinite flat space? A 3-dimensional "screen" that wraps around? Something stranger? Asking the same questions one dimension up leads to one of the great achievements of modern mathematics: Thurston's geometrisation of 3-dimensional shapes, proved by Grigori Perelman in 2002–2003. It includes the Poincaré conjecture, which had been open for a century. Astronomers do look for signs that the universe wraps around.

**Sam:** And have they found any?

**Theo:** Not so far. The universe is under no obligation to be interesting in the way we'd like.

::: found
- A **surface** looks like a piece of the plane near every point. A **closed** surface has no edge and doesn't go on forever. Gluing the edges of a polygon according to arrows produces surfaces: a square gives the sphere, torus, Klein bottle, projective plane, cylinder and Möbius strip.
- Two shapes are **topologically the same** (homeomorphic) if one can be stretched into the other without tearing or gluing.
- The **Euler characteristic** $\chi = V - E + F$ of a map whose faces are discs doesn't depend on the map and doesn't change under stretching. Sphere 2, torus 0, $g$ holes $2 - 2g$, projective plane 1, Klein bottle 0. Joining two surfaces: $\chi(A) + \chi(B) - 2$.
- **Descartes' theorem:** for any polyhedron, total corner gap $= 360° \times \chi$. The proof: $\sum(360° - \text{angles}) = 360°V - 180°\cdot 2E + 360°F$.
- **Curvature** is the smooth version of the corner gap: positive on a ball, negative on a saddle. **Gauss–Bonnet:** the total curvature of a closed surface is $360° \times \chi$ ($= 2\pi\chi$).
- A surface is **orientable** if no loop reverses handedness. The Möbius strip, Klein bottle and projective plane are not orientable.
- **Classification:** every closed surface is a sphere with $g$ handles (orientable, $\chi = 2 - 2g$) or a sphere with $k$ crosscaps (non-orientable, $\chi = 2 - k$). Orientability and $\chi$ together decide which.
:::

## Try it yourself

1. **Warm-up.** Draw the sphere as a globe with just the equator: one vertex on it, one edge (the whole equator) and two faces. Check $\chi = 2$. Then do the same with the octahedron drawn on a sphere. [Hint](hints.html#h2-1)
2. **Two holes.** Glue the edges of an octagon by the pattern $a\,b\,a^{-1}b^{-1}\,c\,d\,c^{-1}d^{-1}$ (going round, $a^{-1}$ means the edge labelled $a$ traversed backwards). Show that all 8 corners become a single point and that $\chi = -2$. [Hint](hints.html#h2-2)
3. **Geodesic domes.** A closed polyhedron is built from equilateral triangles, with 5 or 6 meeting at every corner, and it is topologically a sphere. Show that *exactly 12* corners have 5 triangles, however large the dome is. (A football's 12 pentagons are the same fact in disguise.) [Hint](hints.html#h2-3)
4. **Two Möbius strips.** Sew two Möbius strips together along their boundary circles. Use $\chi$ and orientability to identify the closed surface you get, without drawing it. [Hint](hints.html#h2-4)
5. **Stretch: inside the projective plane.** In the square for the projective plane (both pairs twisted), show that the horizontal middle third is a Möbius strip, and that the rest, the top and bottom thirds glued together, is a disc. So the projective plane is a Möbius strip with a disc sewn onto its edge. [Hint](hints.html#h2-5)

## Where this leads

The sphere is the simplest closed surface, with $\chi = 2$ and positive curvature everywhere. In Chapter 3 it gets a surprising second life. Take the complex numbers, the flat plane in which multiplication means rotation, and add a single extra point called $\infty$. The result is a sphere, the **Riemann sphere**. On it, the icosahedron from Chapter 1 reappears, its 60 rotations now written as formulas. And the projective plane, the sphere with opposite points glued, turns out to be the space of all lines through a point in three dimensions. Its three-dimensional cousin is the space of all rotations, which we'll meet in Chapter 5.
