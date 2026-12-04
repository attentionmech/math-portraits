---
number: 1
slug: ch01
title: The Platonic Solids
subtitle: sixty ways to leave a die exactly as you found it
---

::: scene
Theo rolls a twenty-sided die across the café table. It lands on 17. Nobody cares about the 17. Beside Mira, Scooby opens a notebook. Scooby's habit is to stay quiet while an idea is being found, and then to say it back plainly once it has settled.
:::

## I · Why only five?

**Theo:** Before we play with that die, a question about where it came from. Its faces are all the same triangle. Every corner looks like every other corner. Shapes like that are rare. How many do you think there are?

**Mira:** Shapes where all the faces are the same? Infinitely many, surely. Take a long prism...

**Theo:** Let me be stricter. Every face is the same *regular* polygon, meaning all its sides are equal and all its angles are equal. The same number of faces meet at every corner. And the solid has no dents: it's *convex*, so the straight line between any two points of it stays inside it.

**Sam:** Why ban dents?

**Theo:** Because dented and self-crossing solids are a different, wilder zoo. The rule keeps today's question sharp. With those rules, how many solids are there?

**Mira:** I know the answer is five, because everyone knows the answer is five. I don't know *why* it's five.

**Theo:** Good. Then let's find out. Stand at one corner of the solid and look at the faces meeting there. What can you say?

**Mira:** At least three of them. With two, you'd have two flat pieces back to back, like a sandwich with no filling. That isn't a solid.

**Theo:** And the angles of those faces, the ones at your corner?

**Mira:** If I flatten the corner, like squashing a paper cone, the faces would lie around a point in the plane. If their angles added up to exactly 360°, they'd *already* be flat: no corner at all. So for a real, pointy corner the total has to be less than 360°.

::: note Taken on trust
That at a convex corner the face angles add up to *less* than 360° is a genuine theorem of solid geometry. The flattening picture is the right intuition, and you can make it rigorous by comparing the corner with a pyramid.
:::

**Theo:** So now we need the angle of a regular polygon.

**Mira:** For a square it's 90°, for a triangle 60°. In general… Imagine walking around the edge of a regular polygon with $p$ sides. At each corner I turn by the same amount, and after going all the way round I've turned through 360° in total. So each turn is $360°/p$, and the inside angle is what's left of a straight line: $180° - 360°/p$.

**Theo:** Check it on the pentagon.

**Mira:** $180 - 72 = 108°$. And the hexagon: $180 - 60 = 120°$. So now I can just try everything. Triangles at 60°: three of them make 180°, four make 240°, five make 300°, all less than 360°. Six make 360° exactly: flat. Squares at 90°: three make 270°, four make 360°, flat. Pentagons at 108°: three make 324°, four make 432°, too many. Hexagons at 120°: even three make 360°, flat. And anything with more sides has bigger angles, so three of them already go over.

::: figure ch01-vertex-fans.svg
Regular polygons fanned around a single corner. When the angles add up to less than 360°, the gap (red) can be closed by folding the fan into a pointy corner. When they add up to exactly 360°, the fan lies flat and makes a tiling of the plane, not a solid.
:::

**Mira:** That leaves five possibilities: three, four or five triangles; three squares; three pentagons. So there are five Platonic solids.

**Sam:** No. You've shown there are *at most* five. A corner made of three pentagons is fine on its own, but who says those corners fit together into a closed solid? Maybe the pentagons run into each other on the far side.

**Mira:** …That's fair. "Each corner is possible" isn't the same as "the whole thing closes up".

**Theo:** Sam is right, and it's the classic gap in this argument. To close it, you have to actually *build* each solid. Coordinates are the most honest way. The cube is easy: its corners are the eight points $(\pm1,\pm1,\pm1)$. The octahedron has corners at $(\pm1,0,0)$, $(0,\pm1,0)$, $(0,0,\pm1)$. For the tetrahedron, take every other corner of the cube: $(1,1,1)$, $(1,-1,-1)$, $(-1,1,-1)$, $(-1,-1,1)$.

**Mira:** And the icosahedron? The die?

**Theo:** Its twelve corners are all the points you get from $(0, \pm1, \pm\varphi)$ by cycling the coordinates round, where $\varphi = \tfrac{1+\sqrt5}{2} \approx 1.618$ is the golden ratio. The only fact about $\varphi$ you need is that $\varphi^2 = \varphi + 1$.

::: compute
Check one edge of the icosahedron. Show that the corners $(0,1,\varphi)$ and $(1,\varphi,0)$ are at distance 2 apart, just like $(0,1,\varphi)$ and $(0,-1,\varphi)$. Square the distance, then use $\varphi^2 = \varphi+1$ to simplify.
:::

**Mira:** $1^2 + (\varphi-1)^2 + \varphi^2 = 1 + \varphi^2 - 2\varphi + 1 + \varphi^2 = 2\varphi^2 - 2\varphi + 2$, and replacing $\varphi^2$ by $\varphi+1$ gives $2\varphi + 2 - 2\varphi + 2 = 4$. Distance 2. The golden ratio is doing exactly the job it's needed for.

**Theo:** And the dodecahedron we'll get for free in a moment. So all five exist.

**Scooby:** Here's the whole argument as a budget. Every corner has less than 360° to spend, and at least three faces must meet there. Each face spends its corner angle: a triangle costs 60°, a square 90°, a pentagon 108°, a hexagon 120°. Three hexagons already use up the whole 360°, and bigger polygons cost more still. The only ways to stay under budget are 3, 4 or 5 triangles, 3 squares, or 3 pentagons. The budget proves "at most five". The coordinates prove "at least five". Together: exactly five.

::: figure ch01-five-solids.svg
The five Platonic solids, drawn from the coordinates in the text. Each is determined, up to size, by the kind of face and the number of faces meeting at each corner (a fact we take on trust).
:::

**Mira:** Can I make a table? I want to count corners, edges and faces.

**Theo:** Go ahead. Write $V$, $E$, $F$.

**Mira:** For edges, count around the faces and divide by two, since each edge is shared by two faces. For corners, count around the faces and divide by how many faces meet at each corner. And while I'm at it, the *gap* at each corner, meaning 360° minus the angles that meet there.

| solid | faces | at each corner | $V$ | $E$ | $F$ | gap per corner | total gap |
|---|---|---|---|---|---|---|---|
| tetrahedron | triangles | 3 | 4 | 6 | 4 | 180° | 720° |
| cube | squares | 3 | 8 | 12 | 6 | 90° | 720° |
| octahedron | triangles | 4 | 6 | 12 | 8 | 120° | 720° |
| dodecahedron | pentagons | 3 | 20 | 30 | 12 | 36° | 720° |
| icosahedron | triangles | 5 | 12 | 30 | 20 | 60° | 720° |

**Mira:** Wait. The total gap is 720° every single time. That's two full turns. And look: $V - E + F$ is 2 every time too. $4-6+4$, $8-12+6$, $6-12+8$, $20-30+12$, $12-30+20$. Always 2.

**Sam:** Coincidence. Five examples prove nothing.

**Theo:** Five examples prove nothing, true. But they suggest a lot. The two facts are actually the same fact, and it has nothing to do with regularity. It's about the *sphere*. That's the subject of the next chapter, so hold on to that 720°.

**Mira:** I noticed something else. The cube and the octahedron have the same numbers, just swapped: $V$ and $F$ trade places, 8 and 6. Same for the dodecahedron and the icosahedron, 20 and 12.

**Theo:** Put a dot at the centre of each face of the cube and join the dots on neighbouring faces.

**Mira:** Six faces, six dots… and the dots are exactly the octahedron's corners, $(\pm1,0,0)$ and so on. Every face of the cube becomes a corner of the new solid, and every corner of the cube becomes a face, because three faces of the cube meet there and their three dots make a triangle. That's why $V$ and $F$ swap.

::: figure ch01-duality.svg
Duality. The centres of the cube's faces are the corners of an octahedron, and the centres of the icosahedron's faces are the corners of a dodecahedron. Faces and corners swap roles, while edges cross edges, so $E$ stays the same.
:::

::: note Toolbox · dual
The **dual** of a solid has a corner at the centre of each face of the original. Faces ↔ corners, and edges ↔ edges. Dual solids have the same symmetries, because anything that moves the solid onto itself also moves its face centres onto each other.
:::

**Theo:** The dual of the icosahedron is the dodecahedron, which is the "for free" I promised. And the tetrahedron's dual is another tetrahedron. So the five solids are really three families: tetrahedron, cube–octahedron, icosahedron–dodecahedron. Keep that number in mind. *Three.*

**Scooby:** Duality is a swap of roles. Corners become faces, faces become corners, and each edge is crossed by its partner edge. Anything that moves a solid onto itself also moves its face centres onto each other, so a solid and its dual have exactly the same symmetries. That's why five solids tell only three symmetry stories.

## II · Sixty ways to do nothing

**Theo:** Back to the die. Forget the numbers painted on it. Imagine a blank one. I close my eyes, you pick it up, turn it somehow and put it back so it fills exactly the same space. I open my eyes. Can I tell you did anything?

**Mira:** No. Every face is where a face was. That's what makes a die fair: all the faces look alike.

**Theo:** Each of those turns is a *rotational symmetry* of the icosahedron: a rotation of space that carries the solid exactly onto itself. How many are there?

**Mira:** There are 20 faces, and any face could end up on the bottom, so… 20?

**Theo:** Suppose the bottom face ends up on the bottom again. Is there only one way for that to happen?

**Mira:** Oh. No. The bottom face is a triangle, so I can spin the die a third of a turn about the vertical axis and it still fits. That's three positions for each choice of bottom face. $20 \times 3 = 60$.

**Sam:** You started with 20 and ended with 60. How do I know you won't find another factor of three tomorrow?

**Mira:** Because once the bottom face is in place and I know which way it's spun, everything is fixed. The die is rigid: if one triangle is pinned down, nothing else can move. So every rotation is completely described by two things: *where the bottom face goes* (20 choices) and *how it's spun* (3 choices). There's no room for anything else.

**Sam:** And can every face really reach the bottom?

**Mira:** If some face couldn't, the die wouldn't be fair.

**Theo:** That's exactly the right instinct. It's part of what *regular* means: any face can be carried to any other face by a symmetry. You've just used the most useful counting trick in this book. It deserves a name.

::: note Toolbox · orbit and stabiliser
Fix one thing, say a face. Its **orbit** is every place the symmetries can send it (here, all 20 faces). Its **stabiliser** is the set of symmetries that leave it where it is (here, 3 spins). The **orbit–stabiliser rule**: number of symmetries = size of orbit × size of stabiliser.
:::

**Theo:** The places a face can be sent to form its **orbit**. The symmetries that keep it in place form its **stabiliser**. Number of symmetries = size of orbit × size of stabiliser.

**Scooby:** Think of putting a book back on a shelf. First choose the slot, then choose which way round it faces. The number of ways is slots × ways round. For the die, the "slot" is where the bottom face ends up and the "way round" is the spin. It works because a rigid object is completely pinned down once one face is pinned down, so nothing is counted twice and nothing is missed.

::: compute
Count the same 60 rotations again by fixing something else. A **corner**: 12 corners, and 5 triangles meet at each, so a corner can be spun in 5 ways. An **edge**: 30 edges, and an edge can be flipped end over end. Then do the other four solids.
:::

**Mira:** $12 \times 5 = 60$ and $30 \times 2 = 60$. For the others, using faces: tetrahedron $4 \times 3 = 12$, cube $6 \times 4 = 24$, octahedron $8 \times 3 = 24$, dodecahedron $12 \times 5 = 60$. The duals agree with each other, as they should.

**Theo:** Now let's look at the 60 rotations themselves instead of just counting them. Every rotation turns space about some axis through the centre. Where can that axis come out through the surface of the die?

::: note Taken on trust
That every rotation of space fixing a point is a turn about a single axis through that point. This is Euler's rotation theorem. It's believable, and a short argument with matrices proves it, which we won't need.
:::

**Mira:** The two points where the axis comes out don't move, so they have to be special places that a symmetry can keep still. A corner, if I spin about it. The centre of a face. The midpoint of an edge, if I flip the edge over. Those are the only kinds of point a rotation can hold still without just being "do nothing".

**Theo:** So count by axis.

**Mira:** Corner axes: twelve corners in opposite pairs, so 6 axes. About each I can turn by 72°, 144°, 216° or 288°, which is four non-trivial turns. That's 24. Face axes: 20 faces in opposite pairs, 10 axes, with two non-trivial turns each (120°, 240°). That's 20. Edge axes: 30 edges, 15 axes, one half-turn each. That's 15. Plus doing nothing. $1 + 24 + 20 + 15 = 60$. It matches.

::: figure ch01-icosahedron-axes.svg
Where the rotation axes of the icosahedron come out: through corners (5-fold, gold), through face centres (3-fold, red) and through edge midpoints (2-fold, teal). One axis of each kind is drawn through the solid. Counting the turns about each axis accounts for all 60 rotations.
:::

::: widget solids
:::

**Sam:** "Doing nothing" keeps sneaking in. It's not much of a move.

**Theo:** It's the zero of this arithmetic. Watch. Do one rotation and then another. What do you get?

**Mira:** Something that still puts the die back in its own space, so another one of the 60. Every rotation can be undone by turning back the other way, and the undoing is also one of the 60. And "do nothing" is what you get when you do something and then undo it. That's why Sam's dull move has to be there.

**Theo:** Those three facts are the definition of a **group**.

::: note Toolbox · group
A **group** is a collection of moves (or, later, other things) where (1) doing one and then another gives a member of the collection, (2) every member can be undone by a member, and (3) "do nothing", the **identity**, is a member. The official definition adds a technicality, associativity, which moves always satisfy automatically. The number of members is the group's **order**.
:::

**Theo:** So the 60 rotations form a group of order 60, the *rotation group* of the icosahedron. In ordinary arithmetic, does the order in which you add two numbers matter?

**Mira:** No. $3+5 = 5+3$. You're about to tell me rotations are different.

**Theo:** I'm about to ask you to check. Take the cube, because it's easier to picture. Call $A$ a quarter turn about the vertical axis and $B$ a quarter turn about the left–right axis. Do $A$ then $B$. Then start again and do $B$ then $A$.

::: figure ch01-order-matters.svg
Two quarter turns of a cube, done in the two possible orders. The top face starts red, the front teal and the right gold. The two final positions are different, so "$A$ then $B$" and "$B$ then $A$" are different rotations.
:::

**Mira:** They don't agree. In one order the red face ends up at the front, and in the other it ends up on the right. So the order matters. And what *is* "$A$ then $B$"? It must be one of the 24 rotations, so it's a turn about some axis. Is it another quarter turn?

**Theo:** It isn't. It's a third of a turn about a long diagonal, through two opposite corners. Those are the only two corners it leaves in place.

**Mira:** Two quarter turns make a third of a turn? That's strange.

**Theo:** Strange, and true. I checked it by computer, and Exercise 1.2 asks you to check it by hand by following the eight corners. Two 90° turns about perpendicular axes compose to a 120° turn about a diagonal. Rotations in three dimensions don't commute, and that's not a defect: it's where all the interesting structure comes from.

**Scooby:** So a group is just a collection of reversible moves that can be chained together. What the moves are made of doesn't matter; how they combine does. And the combining can depend on the order, like getting dressed: socks then shoes is not shoes then socks. Ordinary numbers hide this, because $3 + 5 = 5 + 3$. Rotations don't hide it.

## III · Who is this group?

**Sam:** Fine. Sixty moves, they combine, they don't commute. Is this group something anyone has met before, or is it just its own thing?

**Theo:** Start with the smallest solid. Every rotation of the tetrahedron moves its four corners around among themselves. So every rotation *shuffles* four things. How many shuffles of four things are there?

**Mira:** Four choices for where the first goes, three for the second, and so on: $4! = 24$. But the tetrahedron only has 12 rotations, so we only get half of the shuffles. Which half?

**Theo:** Try a simple one. Can a rotation swap two corners and leave the other two where they are?

**Mira:** If corners 3 and 4 stay put, the axis has to go through both of them, since a turn only keeps the points on its axis still. But 3 and 4 aren't opposite each other, so a line through both of them doesn't pass through the centre. That can't be a rotation axis. A *mirror* could do that swap, by reflecting in the plane through 3, 4 and the centre. But a mirror turns a right hand into a left hand, and no rotation does that. So no single swaps.

**Theo:** Then what do the rotations actually do?

**Mira:** A third-turn about a corner axis keeps one corner and cycles the other three round. A half-turn about an edge axis swaps two pairs at once, like 1↔2 and 3↔4. Count: 8 three-cycles from the 4 corner axes, 3 double swaps from the 3 edge axes, and the identity. That's 12. Fine, but I want a rule that says which shuffles these are without listing them.

**Theo:** Every shuffle can be built out of single swaps. A three-cycle $1 \to 2 \to 3 \to 1$ is two swaps: swap 1 and 2, then swap 1 and 3. Check it.

**Mira:** Corner 1 goes to 2, then stays put because the second swap doesn't involve 2, so 1 lands at 2. Corner 2 goes to 1, then 1 goes to 3, so 2 lands at 3. Corner 3 isn't touched by the first swap, then goes to 1. So $1\to2\to3\to1$. Yes, two swaps. And a double swap is obviously two swaps. So all twelve rotations are made of an *even* number of swaps. Is that the rule? The even shuffles?

**Sam:** Hold on. Could the same shuffle be built from an even number of swaps one way and an odd number another way? Then "even" would mean nothing.

**Theo:** That's the right worry, and it has a neat answer. Write the four things in a row, like $3\,1\,4\,2$. Count the *out-of-order pairs*: pairs where a bigger number stands left of a smaller one.

**Mira:** In $3\,1\,4\,2$: (3,1), (3,2), (4,2). Three of them.

**Theo:** Now swap any two entries. How does the count change?

**Mira:** If they're next to each other, only that one pair changes its order, so the count goes up or down by exactly 1. If they're further apart, the entries in between matter too. Take one entry $m$ in the middle. It makes a pair with each of the two swapped entries, and after the swap each of those two pairs may have changed its order. Each change is $+1$ or $-1$, so $m$ changes the count by $-2$, $0$ or $+2$: an even amount. Entries outside the stretch aren't affected at all. And the swapped pair itself always changes by exactly 1. So the total change is odd. Every swap changes the count by an odd number!

**Theo:** So?

**Mira:** So every swap flips the count between even and odd. Start from $1\,2\,3\,4$ with zero out-of-order pairs, which is even. After an even number of swaps the count is even, after an odd number it's odd. Since the count only depends on the final arrangement, a shuffle can't be both. "Even" is a genuine property.

**Scooby:** The out-of-order count is like a light switch that every swap flicks. Whichever two things you swap, its parity flips: even becomes odd, odd becomes even. Start from the tidy order with the switch "off" (zero, even). Then the final position of the switch tells you whether you used an odd or an even number of swaps, whatever route you took. That's why "even shuffle" means something.

::: note Toolbox · permutations
A shuffle of $n$ things is a **permutation**. All of them together form the **symmetric group** $S_n$, of order $n!$. A permutation is **even** or **odd** according to whether it is built from an even or an odd number of swaps. That's well-defined, by the out-of-order count. The even ones form the **alternating group** $A_n$, of order $n!/2$.
:::

**Theo:** The even shuffles of four things are called $A_4$. There are $24/2 = 12$ of them, and the tetrahedron's rotations give each of them exactly once. The rotation group of the tetrahedron *is* $A_4$, in the sense that matters: there's a one-to-one match between the two that respects combining. Mathematicians call that an **isomorphism**.

**Mira:** And the cube? It has 24 rotations, and $4! = 24$. Is there something four-ish in a cube?

**Sam:** Four long diagonals, corner to opposite corner.

**Mira:** Every rotation shuffles the four diagonals… A quarter turn about a face axis cycles all four round. A cycle of four is three swaps, which is odd! So the cube does produce odd shuffles too. If every rotation gives a different shuffle, the 24 rotations give all 24 shuffles: the cube's group is $S_4$.

**Theo:** They do all give different shuffles. Exercise 1.4 is about that. And now the icosahedron. Its group has order 60, which is half of $5! = 120$. Find five things it shuffles.

**Mira:** Five… There are 12 corners and 20 faces and 30 edges. None of those is five.

**Theo:** Take the 15 edge axes, the 2-fold ones. Look for ones at right angles to each other.

**Mira:** I can't see that in my head.

**Theo:** Nobody can. I computed it. Each edge axis is perpendicular to exactly two others, and those two are perpendicular to each other. So the 15 axes fall into 5 triples, each made of three mutually perpendicular lines, like the $x$, $y$ and $z$ axes. That's five hidden coordinate frames inside the die.

::: figure ch01-five-frames.svg
The fifteen 2-fold axes of the icosahedron split into five triples of mutually perpendicular axes: five "coordinate frames" hidden inside the die. Every rotation of the icosahedron shuffles the five frames. (The cube in Figure 1.3 has one such frame, its three face axes. The icosahedron has five.)
:::

**Mira:** A rotation doesn't change angles, so it carries right angles to right angles and frames to frames. So every rotation shuffles the five frames. Now which shuffles? Let me use orbits. A fifth-turn about a corner, done five times, gives "do nothing". So if I follow one frame, it comes back after five steps, and its orbit under repeated fifth-turns has size 1 or 5. So a fifth-turn either fixes all five frames or cycles all five round.

**Theo:** And the others?

**Mira:** A third-turn: orbit sizes 1 or 3, so it either fixes everything or makes a 3-cycle and fixes two frames. A half-turn: orbit sizes 1 or 2, so it fixes everything, swaps one pair, or swaps two pairs.

**Theo:** The computer says, and Exercise 1.3 asks you to prove, that the half-turns always swap two pairs and fix one frame: the frame containing their own axis. No rotation except the identity fixes everything.

**Mira:** Then: a 5-cycle is four swaps, even. A 3-cycle is two swaps, even. A double swap is even. So *every* rotation gives an even shuffle of the frames. And two different rotations can't give the same shuffle: if they did, doing one and then undoing the other would fix every frame, and only "do nothing" does that. So the 60 rotations give 60 different even shuffles, which is all of them. The icosahedron's group is $A_5$. And the counts match perfectly! In $A_5$ there should be 24 five-cycles, and we had 24 corner turns. There should be 20 three-cycles, and we had 20 face turns. And 15 double swaps against 15 edge half-turns.

**Theo:** Check those counts directly, as shuffles. How many 5-cycles are there among five things?

**Mira:** Put thing 1 first; the other four can follow in any order: $4! = 24$. Three-cycles: choose which three things move, $\binom{5}{3} = 10$, times 2 directions, so 20. Double swaps: choose the one that stays, 5 ways, then split the other four into two pairs, 3 ways, so 15. Yes: $1 + 24 + 20 + 15 = 60$, on both sides.

**Scooby:** Step back for a moment. A die doesn't *look* like five things being shuffled. But every one of its 60 turns rearranges the five hidden frames, different turns rearrange them differently, and the rearrangements are exactly the even ones. So "the turns of the icosahedron" and "the even shuffles of five things" are one group in two costumes. The matching counts, 24, 20 and 15, are the costumes fitting perfectly. That's what an isomorphism is: the same pattern of combining, carried by different objects.

## IV · Every finite way to turn a ball

**Theo:** We have three groups now: $A_4$, $S_4$ and $A_5$, of orders 12, 24 and 60. Here's the big question. What are *all* the finite groups of rotations of space? That means any finite collection of rotations about a common centre that forms a group.

**Mira:** The easy ones first: turns about a single axis by multiples of $360°/n$. That's a group of order $n$ for every $n$, the **cyclic** group. Then the three Platonic groups. The cube and the dodecahedron don't add anything new, because duals have the same group. So: cyclic groups, $A_4$, $S_4$, $A_5$.

**Sam:** Take a regular $n$-gon, a flat polygon. Treat it as a very thin solid, a "dihedron" with two faces. Its rotations aren't only the spins in its plane. You can also flip it over by a half-turn about an axis lying in the plane.

**Mira:** So that's $n$ spins and $n$ flips, $2n$ rotations in total, for every $n$. The **dihedral** groups. I threw them out because a flat polygon isn't a solid.

**Theo:** The classification doesn't care what we think is pretty. Let's do it properly and see whether anything else is hiding. Take any finite rotation group $G$ of order $N$, bigger than 1 (the group with only "do nothing" in it is too dull to count), and think about the sphere around the centre. Each rotation other than the identity has an axis, which pierces the sphere at two points. Call those its **poles**.

::: compute
Count the pairs (a rotation $g \neq$ identity, a pole fixed by $g$) in two ways.

**First way:** each of the $N-1$ non-identity rotations has exactly 2 poles, giving $2(N-1)$.

**Second way:** sort the poles into orbits under $G$. If a pole has stabiliser of size $n$, it is fixed by $n-1$ non-identity rotations, and by orbit–stabiliser its orbit has $N/n$ poles, all with the same $n$. Summing over the orbits and dividing by $N$:

$$2 - \frac{2}{N} \;=\; \sum_{\text{orbits } i} \left(1 - \frac{1}{n_i}\right).$$
:::

**Mira:** The left side is at least 1, since $N \ge 2$, and less than 2. Each term on the right is at least $\tfrac12$, since $n_i \ge 2$, and less than 1. So with one orbit the right side is less than 1, which is too small. With four or more orbits it's at least 2, which is too big. So there are two orbits or three.

**Theo:** Two first.

**Mira:** $2 - \tfrac2N = 2 - \tfrac1{n_1} - \tfrac1{n_2}$, so $\tfrac1{n_1} + \tfrac1{n_2} = \tfrac2N$. But a stabiliser can't be bigger than the whole group, so $n_i \le N$ and each fraction is at least $\tfrac1N$. They can only add up to $\tfrac2N$ if both $n_1$ and $n_2$ equal $N$. Two poles, each fixed by everything: one axis. That's the cyclic group.

**Theo:** And three?

**Mira:** Rearranging gives $\tfrac1{n_1} + \tfrac1{n_2} + \tfrac1{n_3} = 1 + \tfrac2N$, which is just *more than 1*. Put them in order, $n_1 \le n_2 \le n_3$. If $n_1 \ge 3$, the sum is at most $1$, which is too small. So $n_1 = 2$, and then $\tfrac1{n_2} + \tfrac1{n_3} > \tfrac12$. If $n_2 = 2$, anything works for $n_3$. If $n_2 = 3$, then $n_3$ can be 3, 4 or 5. If $n_2 \ge 4$, the sum is at most $\tfrac12$, which is too small. So the triples are
$$(2,2,n),\quad (2,3,3),\quad (2,3,4),\quad (2,3,5),$$
and solving for $N$ gives $2n$, 12, 24, 60. That's dihedral, tetrahedral, cube, icosahedral. So Sam's dihedra were in the equation all along, and nothing else is hiding.

::: note A simplification
The equation shows that a finite rotation group must have the *pole pattern* of one of these. To finish the proof you also check that each pattern comes from only one group, up to turning the whole picture. That's a pleasant geometric argument that we skip.
:::

**Mira:** And $\tfrac12 + \tfrac1p + \tfrac1q > 1$… I've seen this inequality before, haven't I?

**Theo:** Have you?

**Mira:** At the start! The corner condition: $q$ faces, each a $p$-gon, with $q\,(180° - 360°/p) < 360°$. Divide by $360°\,q$: $\tfrac12 - \tfrac1p < \tfrac1q$. That's $\tfrac12 + \tfrac1p + \tfrac1q > 1$. The *same* inequality, coming from completely different questions: one about angles, one about counting fixed points.

**Scooby:** Here's why the same inequality turns up twice. Both times, something has to fit around a point of the sphere without running out of room. For the solids, the faces at a corner must leave a gap. For the rotation groups, the turns about the three kinds of pole must fit together into a finite tiling of the sphere, as in Figure 1.7. "$\tfrac1p + \tfrac1q + \tfrac1r > 1$" is the arithmetic of not running out of room. It has only one infinite family of solutions, the dihedral ones, and exactly three exceptions: tetrahedron, cube, icosahedron.

**Theo:** And the triple says exactly what you'd hope. In the icosahedral group, the three orbits of poles are the 12 corners with $n = 5$, the 20 face centres with $n = 3$, and the 30 edge midpoints with $n = 2$. Here's one more picture of it.

::: figure ch01-235-tiling.svg
Cut the sphere using the icosahedron's 15 mirror planes. You get 120 congruent triangles, each with one corner at a 5-fold pole, one at a 3-fold pole and one at a 2-fold pole. Their angles are $180°/5$, $180°/3$ and $180°/2$. The 60 rotations carry one shaded triangle to each of the 60 triangles of the same shade.
:::

**Mira:** The angles add up to more than 180°. That's allowed on a sphere, I suppose.

**Theo:** It is. The excess is 6° per triangle, and $120 \times 6° = 720°$.

**Mira:** 720° again! The total gap from the start of the chapter.

**Sam:** All right, I'm impressed by the bookkeeping. But why build a book around one group of order 60?

**Theo:** Two reasons. First, $A_5$ is the smallest group that can't be broken down into simpler groups, apart from the dull ones made by repeating a single turn. That indivisibility is the heart of why no formula like the quadratic formula can solve every equation of degree five. Second, the triple $(2,3,5)$ is going to keep coming back: on the Riemann sphere, in the quaternions, in a four-dimensional solid with 600 cells, and finally in E8, whose defining diagram is a tree with three arms of lengths 2, 3 and 5 (counting the centre node in each arm).

**Mira:** All from one die.

**Theo:** All from one die. Roll it again. Nobody cares about the 17.

::: found
- A **regular polygon** has equal sides and equal angles. The angle of a regular $p$-gon is $180° - 360°/p$.
- A **Platonic solid** is a convex solid whose faces are identical regular polygons, with the same number meeting at every corner. There are **exactly five**, with $\{p, q\}$ = $\{3,3\}$ tetrahedron, $\{4,3\}$ cube, $\{3,4\}$ octahedron, $\{5,3\}$ dodecahedron, $\{3,5\}$ icosahedron. Here $p$ is the number of sides of a face and $q$ the number of faces at a corner. The condition is $\tfrac1p + \tfrac1q > \tfrac12$.
- For all five, $V - E + F = 2$ and the corner gaps add up to $720°$. (Chapter 2 explains why.)
- **Duality** swaps faces and corners: cube ↔ octahedron, dodecahedron ↔ icosahedron, tetrahedron ↔ tetrahedron. Duals have the same symmetries.
- A **group** is a collection of moves closed under combining, containing the identity and every move's undoing. **Orbit–stabiliser**: $|G| = |\text{orbit}| \times |\text{stabiliser}|$.
- Rotation groups: tetrahedron $\cong A_4$ (order 12), cube and octahedron $\cong S_4$ (order 24), dodecahedron and icosahedron $\cong A_5$ (order 60). Here $S_n$ is all permutations of $n$ things, and $A_n$ is the **even** ones. Even/odd is well-defined because every swap changes the number of out-of-order pairs by an odd number.
- Rotations in space don't commute in general. Two quarter turns of a cube about perpendicular axes make a third of a turn about a diagonal.
- **Classification:** every finite group of rotations of space is cyclic (order $n$), dihedral (order $2n$), tetrahedral, octahedral or icosahedral. The proof counts poles and arrives at $\tfrac1{n_1} + \tfrac1{n_2} + \tfrac1{n_3} > 1$.
:::

## Try it yourself

1. **Warm-up.** Use orbit–stabiliser to count the rotations of the dodecahedron in three ways: by faces, by corners and by edges. Then count them by axis type, as Mira did for the icosahedron. [Hint](hints.html#h1-1)
2. **Two quarter turns.** On the cube with corners $(\pm1,\pm1,\pm1)$, let $A$ be a quarter turn about the $z$-axis and $B$ a quarter turn about the $x$-axis. Work out where each corner goes under "$A$ then $B$", find the two corners that stay put, and confirm that the result is a third of a turn about a long diagonal. [Hint](hints.html#h1-2)
3. **One fixed frame.** The angles between pairs of 2-fold axes of the icosahedron are 36°, 60°, 72° and 90°, and nothing else. Show that a half-turn about one 2-fold axis maps a frame (three mutually perpendicular lines) to itself only if its axis is one of the three lines, or makes 45° with two of them. Conclude that each half-turn fixes exactly one of the five frames. [Hint](hints.html#h1-3)
4. **Inside the cube.** Show that the 24 rotations of the cube give 24 *different* shuffles of the four long diagonals. Then find the 12 rotations that give *even* shuffles, and identify them as the rotations of a tetrahedron hiding inside the cube. [Hint](hints.html#h1-4)
5. **Stretch: dihedral poles.** For the dihedral group of order $2n$ (rotations of a flat regular $n$-gon), find the three orbits of poles and check the equation $2 - 2/N = \sum (1 - 1/n_i)$. What changes between $n$ even and $n$ odd? [Hint](hints.html#h1-5)

## Where this leads

Two numbers kept appearing in this chapter without explanation: $V - E + F = 2$ and the total corner gap of $720°$. Neither of them cares whether the solid is regular. Squash a cube, chop corners off a tetrahedron, and they survive. In Chapter 2 we find out what they *do* care about: the overall shape of the surface. The sphere gives 2. A doughnut gives 0. And some surfaces, like the Möbius strip and the Klein bottle, turn out to have only one side. The gap at each corner turns out to be a way of measuring *curvature*, and adding up curvature over a whole surface measures its shape. That idea, the Gauss–Bonnet theorem, is one of the most beautiful in geometry. The icosahedron, meanwhile, waits for Chapter 3, where it reappears drawn on a sphere of complex numbers.
