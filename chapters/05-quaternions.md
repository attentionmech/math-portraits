---
number: 5
slug: ch05
title: Quaternions and the 3-Sphere
subtitle: rotations, one dimension up
---

::: scene
Theo has brought a postcard of a small stone bridge over a canal in Dublin. On 16 October 1843, William Rowan Hamilton walked under it with his wife, had the idea he had been chasing for years, and scratched it into the stone with a penknife: $i^2 = j^2 = k^2 = ijk = -1$. Scooby copies the formula into the notebook.
:::

## I · An arithmetic for space

**Theo:** Chapter 3 gave us an arithmetic for turning a *plane*: multiply by a complex number and you rotate and stretch. Hamilton wanted the same thing for *space*: numbers that turn three-dimensional objects when you multiply by them.

**Mira:** The obvious try is one more dimension: numbers $a + bi + cj$, with $i^2 = j^2 = -1$. Then you need to decide what $ij$ is.

**Theo:** That's exactly what Hamilton tried for about ten years, and it never worked. Here's a short reason why. We want lengths to multiply, as they did for complex numbers: $|pq| = |p|\,|q|$. Take whole numbers. With complex numbers, "lengths multiply" says that a sum of two squares times a sum of two squares is again a sum of two squares. With three coordinates, what would it say?

**Mira:** That a sum of three squares times a sum of three squares is again a sum of three squares. Let me test small cases. $3 = 1 + 1 + 1$. $5 = 4 + 1 + 0$. Their product is 15. Can 15 be written as a sum of three squares? The squares below 15 are 0, 1, 4, 9. $9 + 4 + 1 = 14$, $9 + 4 + 4 = 17$, $9 + 1 + 1 = 11$, $4 + 4 + 4 = 12$, $9 + 9 = 18$… No. 15 doesn't work.

**Theo:** So no multiplication of three-dimensional numbers can make lengths multiply, at least not one that works on whole-number coordinates the way complex multiplication does. Hamilton's insight on the bridge was to stop fighting it and use *four* coordinates: $q = a + bi + cj + dk$, with
$$i^2 = j^2 = k^2 = ijk = -1.$$
These are the **quaternions**.

::: note A simplification
The "15" argument shows that no *bilinear* rule (one that multiplies out like ordinary brackets) can make lengths multiply in three dimensions. The full theorem, by Hurwitz (1898), is that this works only in dimensions 1, 2, 4 and 8: the real numbers, complex numbers, quaternions and octonions.
:::

**Mira:** Let me get the products of $i$, $j$, $k$ from the carved rule. $ijk = -1$. Multiply both sides on the right by $k$: $ijk \cdot k = ij \cdot k^2 = -ij$, and the right side is $-k$. So $-ij = -k$, which means $ij = k$.

**Theo:** And $ji$?

**Mira:** I'd guess $ji = k$ as well… but let me check. From $ij = k$: multiply on the left by $i$: $i \cdot ij = i^2 j = -j$, so $ik = -j$. Multiply $ij = k$ on the right by $j$: $ij^2 = -i = kj$, so $kj = -i$. Similarly $jk = i$ and $ki = j$. Now $ji$: $j \cdot i = j \cdot (jk) = j^2 k = -k$. So $ji = -k$, not $k$. The order matters!

**Theo:** Your guess was the natural one, and it's wrong for a good reason. Where have you met a multiplication in which the order matters?

**Mira:** Chapter 1: rotations of a cube. A quarter turn about one axis then another isn't the same as the other way round. So if quaternions are going to describe rotations in space, they *had* to be non-commutative. Complex numbers commute because turning in a plane commutes.

::: figure ch05-rules.svg
Hamilton's rules. Going round the triangle in the direction of the arrows, the product of two neighbours is the third: $ij = k$, $jk = i$, $ki = j$. Going against the arrows gives the negative: $ji = -k$, $kj = -i$, $ik = -j$.
:::

**Scooby:** So this is the price of moving from the plane to space. In the plane, the order of turns never matters, and the complex numbers commute. In space, it does matter, so any arithmetic of turning in space must care about order. Hamilton's leap was to accept that, and to go up to four coordinates so that lengths would still multiply.

**Theo:** Does it actually work? Try a product.

::: compute
Multiply $(1 + i)(i + j)$ using the rules: $1 \cdot i + 1 \cdot j + i \cdot i + i \cdot j = i + j - 1 + k$. So the product is $-1 + i + j + k$, with length $\sqrt{1 + 1 + 1 + 1} = 2$. The factors have lengths $\sqrt2$ and $\sqrt2$. Now multiply in the other order, $(i + j)(1 + i)$, and check that you get $-1 + i + j - k$: a different answer, but also of length 2.
:::

**Mira:** $(i + j)(1 + i) = i + i^2 + j + ji = i - 1 + j - k$. Yes. Different from the other order, but the same length. So lengths multiply in at least this case.

**Theo:** They do in every case. It's the four-square identity, which Euler had found a century earlier without knowing what it meant. As with complex numbers, the **conjugate** $\bar q = a - bi - cj - dk$ satisfies $q\bar q = a^2 + b^2 + c^2 + d^2 = |q|^2$. So every nonzero quaternion has an inverse, $\bar q / |q|^2$.

::: note Toolbox · quaternions
A **quaternion** is $q = a + bi + cj + dk$, with $i^2 = j^2 = k^2 = ijk = -1$. Hence $ij = k = -ji$, $jk = i = -kj$, $ki = j = -ik$. Multiplication is associative but not commutative. **Length:** $|q| = \sqrt{a^2 + b^2 + c^2 + d^2}$, and $|pq| = |p|\,|q|$. **Conjugate:** $\bar q = a - bi - cj - dk$, with $q\bar q = |q|^2$. The number $a$ is the **real part**, and $bi + cj + dk$ is the **pure part**.
:::

## II · The 3-sphere

**Theo:** For complex numbers, the ones of length 1 formed a circle, and multiplying by them was turning. What do the quaternions of length 1 form?

**Mira:** All $(a, b, c, d)$ with $a^2 + b^2 + c^2 + d^2 = 1$. That's a "sphere" in four-dimensional space. I can't picture it.

**Theo:** Then build up to it. A circle is the set of points at distance 1 from a centre in the plane. How could you describe a circle to someone who only knows line segments?

**Mira:** Two arcs, top and bottom, each of which is basically a bent segment, glued at their two end points.

**Theo:** And a sphere, to someone who only knows flat discs?

**Mira:** Two discs, the northern and southern hemispheres, glued along their boundary circles. So the pattern is… a "3-sphere" is two solid balls glued along their boundary spheres. Every point on the surface of one ball is identified with the matching point on the surface of the other. If I walk out of the first ball through its surface, I walk straight into the second ball.

::: figure ch05-spheres.svg
Each sphere is two copies of a ball one dimension down, glued along their edges. A circle is two arcs glued at their ends; a sphere is two discs glued along a circle; the **3-sphere** is two solid balls glued along their boundary spheres.
:::

**Theo:** Exactly. And there's a second picture, from Chapter 3. Stereographic projection turned the sphere minus one point into the flat plane. One dimension up, it turns the 3-sphere minus one point into ordinary three-dimensional space. So the 3-sphere is *all of space, plus a single point at infinity*.

**Mira:** And the unit quaternions multiply among themselves, since lengths multiply: $1 \times 1 = 1$. So the 3-sphere is also a group.

**Theo:** Which is rare. The circle is a group (the unit complex numbers), and the 3-sphere is a group (the unit quaternions). The ordinary sphere, the 2-sphere, can't be made into a group in any continuous way.

::: note Taken on trust
That the only spheres that can be given a continuous multiplication with inverses are the circle and the 3-sphere (and the two-point "0-sphere"). For the 2-sphere it follows from the hairy ball theorem of Chapter 2.
:::

**Scooby:** So the unit quaternions are a curved, finite, three-dimensional world with no edge: the 3-sphere. You can think of it as two balls glued together, or as all of space plus one point at infinity. And unlike our ordinary sphere, it carries its own multiplication.

## III · Turning space

**Theo:** Now the payoff. A point of space $(x, y, z)$ can be written as a *pure* quaternion, $v = xi + yj + zk$. Given a unit quaternion $q$, consider
$$v \;\mapsto\; q\,v\,\bar q.$$

**Mira:** Why sandwich it? Why not just $qv$?

**Theo:** Try $qv$ with $q = i$ and $v = i$.

**Mira:** $i \cdot i = -1$. That's not a pure quaternion any more: it's left space and landed on the real axis. The sandwich must fix that. Let me try $q = i$ with the sandwich. Since $\bar i = -i$, the map is $v \mapsto -ivi$. For $v = i$: $-i \cdot i \cdot i = -i^3 = i$. For $v = j$: $-i\,j\,i = -i(ji) = -i(-k) = ik = -j$. For $v = k$: $-i\,k\,i = -i(ki) = -ij = -k$. So $i$ stays put, while $j$ and $k$ change sign. That's a half-turn about the $i$-axis!

**Theo:** In general, every unit quaternion can be written as
$$q = \cos\tfrac{\theta}{2} + \sin\tfrac{\theta}{2}\,(u_1 i + u_2 j + u_3 k),$$
where $u = (u_1, u_2, u_3)$ is a direction of length 1. The sandwich $v \mapsto q v \bar q$ is then the rotation by angle $\theta$ about the axis $u$.

**Mira:** For $q = i$: $\cos\frac\theta2 = 0$ and $\sin\frac\theta2 = 1$, so $\frac\theta2 = 90°$ and $\theta = 180°$. A half-turn about $i$. It matches. But why the *half* angle?

::: note Checked by computer
That $q v \bar q$ is a rotation by $\theta$ about $u$ was compared with the standard rotation formula for 300 random axes, angles and vectors in this chapter's script. You can see why the angle doubles: $v$ is multiplied by $q$ on the left *and* by $\bar q$ on the right, so the turn is applied twice, each time by half.
:::

**Sam:** Here's what bothers me about the half angle. Replace $q$ by $-q$. The sandwich is $(-q)\,v\,(-\bar q) = q v \bar q$. The two minus signs cancel. So $q$ and $-q$ give the *same* rotation.

**Mira:** Then every rotation has two quaternions. Just like in Chapter 3, where every rotation had two matrices, $M$ and $-M$!

**Theo:** It's exactly the same phenomenon. Write the quaternion $a + bi + cj + dk$ as two complex numbers, $\alpha = a + bi$ and $\beta = c + di$, and arrange them in the matrix
$$\begin{pmatrix} \alpha & \beta \\ -\bar\beta & \bar\alpha \end{pmatrix}.$$
That's precisely the rotation form from Chapter 3, with $|\alpha|^2 + |\beta|^2 = 1$. Multiplying the quaternions is the same as multiplying the matrices. The unit quaternions *are* the rotation matrices of the Riemann sphere, and the "two for one" is the same two.

::: note Toolbox · the double cover
Each unit quaternion $q$ gives the rotation $v \mapsto q v \bar q$ of space, by angle $\theta$ about $u$ if $q = \cos\frac\theta2 + \sin\frac\theta2\,u$. Every rotation comes from exactly two quaternions, $q$ and $-q$. So the 3-sphere of unit quaternions **covers** the space of rotations twice. As matrices, the unit quaternions are called $SU(2)$, and the rotations of space $SO(3)$.
:::

**Mira:** Follow a single turn as it grows. At 0°, $q = 1$. At 180°, $q = \cos 90° + \sin 90°\,u = u$. At 360°, $q = \cos 180° = -1$. So after a full turn the object is back where it started, but its quaternion is $-1$, not 1. You have to keep turning to 720° to get $q = 1$ again.

::: figure ch05-double-cover.svg
A cube turned about the vertical axis by 0°, 180°, 360°, 540° and 720°. It looks the same at 0°, 360° and 720°. Its quaternion $q = \cos\frac\theta2 + \sin\frac\theta2\,k$ travels round a circle at half speed: 1 at 0°, $-1$ at 360°, and only back to 1 at 720°.
:::

**Sam:** That's bookkeeping. The cube can't tell the difference between 0° and 360°.

**Theo:** The cube can't. But try this with a cup of coffee held flat on your palm. Rotate your hand under your arm through a full turn, 360°, keeping the cup level. Your arm ends up twisted. Keep going in the same direction, over your head, for a second full turn, and your arm comes back untwisted. The cup came back after one turn. The cup *together with your arm* needed two.

**Mira:** So the quaternion is keeping track of the arm, not just the cup.

**Theo:** Exactly. And it's not only a party trick. Electrons and neutrons behave like the arm: turn one by 360° and its quantum state picks up a minus sign. For neutrons this was measured directly in 1975. Physicists call such objects **spinors**, and the unit quaternions are where they live.

::: widget quaternion
:::

**Scooby:** Here's the picture to keep. A rotation of space knows only where everything ends up. A unit quaternion also remembers *how you got there*, up to one bit of information: an even or odd number of full turns. That bit is the sign of $q$. Two quaternions, $\pm q$, for each rotation. In Chapter 3 that "two" looked like an annoying duplicate. Here it's a real piece of geometry: the 3-sphere wraps twice around the space of all rotations.

## IV · Circles everywhere

**Theo:** One more picture of the 3-sphere, because it's too beautiful to skip. Take a unit quaternion $q$ and look at where its rotation sends the point $i$: $q\,i\,\bar q$. That's a point on the ordinary unit sphere. Which quaternions send $i$ to the same place?

**Mira:** If $q$ and $q'$ both send $i$ to the same point, then $\bar q q'$ sends $i$ to itself, so it's a rotation about the $i$-axis by some angle. Those quaternions are $\cos t + i\sin t$, for any $t$. So $q' = q(\cos t + i\sin t)$, and as $t$ varies that traces out a whole circle in the 3-sphere.

**Theo:** So the 3-sphere is completely filled by circles, one circle above each point of the ordinary sphere, with no two circles meeting. This is the **Hopf fibration**, found by Heinz Hopf in 1931. And when you look at the circles through stereographic projection, there's a surprise.

::: figure ch05-hopf.svg
The Hopf fibration. Left: the circles of quaternions lying above some points of the ordinary sphere, drawn in ordinary space using stereographic projection. The circles above one latitude of the sphere lie on a doughnut-shaped surface, and the circles for two latitudes lie on two nested doughnuts. Right: the chosen points on the sphere. Any two of the circles are linked like two links of a chain.
:::

**Mira:** They're linked! Every pair of circles goes through each other, like links in a chain. You can't pull any two of them apart.

::: note Checked by computer
The amount of linking between two closed curves can be computed by an integral of Gauss. For two Hopf circles chosen at random, the script gets $1.0000$: linked exactly once.
:::

**Scooby:** It's worth stopping on this. The 3-sphere is made entirely of circles, one for every point of an ordinary sphere, and every one of them is linked with every other. Nothing like that happens in a world you can draw on paper: you can't fill a plane with circles at all, let alone linked ones. The 3-sphere is a genuinely new kind of space, and quaternions are what let us see inside it.

## V · The binary icosahedral group

**Theo:** Back to the die, one more time. The icosahedron has 60 rotations. Each one is given by two unit quaternions, $\pm q$. So there are 120 quaternions in all. Do they form a group?

**Mira:** If $p$ and $q$ both give icosahedron rotations, then $pq$ gives the rotation "first $q$, then $p$", which is again an icosahedron rotation. So $pq$ is one of the 120. And inverses work the same way. So yes: a group of order 120. Is it just "the icosahedral group, twice"?

**Theo:** Test it. In "the icosahedral group, twice", meaning $A_5$ together with a separate sign, a half-turn with sign $+$ is still a half-turn: do it twice and you're back to the start. How many elements of the 120 have that property, $q^2 = 1$?

**Mira:** A half-turn has $\theta = 180°$, so $q = \cos 90° + \sin 90°\,u = u$, a pure quaternion. And $u^2 = -|u|^2 = -1$, not 1. So doing $q$ twice gives $-1$, and four times gives 1. The 15 half-turns become 30 quaternions with $q^2 = -1$. The only element with $q^2 = 1$, apart from 1 itself, is $-1$. So it's *not* simply "two copies". It's a new group, more tightly knotted than $A_5$.

**Theo:** It's called the **binary icosahedral group**, and it can be written down completely. The 120 quaternions are the 24 numbers
$$\pm 1,\; \pm i,\; \pm j,\; \pm k,\quad \tfrac12(\pm 1 \pm i \pm j \pm k),$$
together with the 96 numbers you get from $\tfrac12(0 \pm i \pm \varphi^{-1} j \pm \varphi k)$ by all *even* rearrangements of the four positions. Yes, the golden ratio again, and the even permutations from Chapter 1.

::: note Checked by computer
The script builds these 120 quaternions, checks they are closed under multiplication, and checks that they give each of the 60 rotations of the icosahedron with corners $(0, \pm1, \pm\varphi)$ exactly twice. The first 24 on their own also form a group, the **binary tetrahedral group**. Adding the 24 numbers $\frac{1}{\sqrt2}(\pm1 \pm i)$ and their rearrangements gives the **binary octahedral group** of order 48.
:::

**Mira:** Sort them by their real part, the $a$ in $a + bi + cj + dk$. The real part is $\cos\frac\theta2$, so it records the angle of the rotation.

::: figure ch05-layers.svg
The 120 quaternions of the binary icosahedral group, sorted by their real part. The counts read the same in both directions: 1, 12, 20, 12, 30, 12, 20, 12, 1.
:::

**Mira:** 1 at real part 1: the quaternion 1 itself. Then 12 at $\varphi/2 = \cos 36°$: those are the turns by 72° about the six corner axes, with two directions each. Then 20 at $\frac12 = \cos 60°$: turns by 120° about the ten face axes. Then 12 at $\frac{1}{2\varphi} = \cos 72°$: turns by 144°. Then 30 at 0: the half-turns. And then it repeats in reverse with minus signs: 1, 12, 20, 12, 30, 12, 20, 12, 1.

**Theo:** Now treat the 120 as points on the 3-sphere and ask how close they are to each other.

**Mira:** The 12 nearest to the point 1 are those at real part $\varphi/2$. Hmm, and those 12 rotations come from the six corner axes of the icosahedron, two each. So the 12 nearest neighbours of 1 are arranged like… the 12 corners of an icosahedron?

**Theo:** They are: a small icosahedron, sitting around the point 1 in the 3-sphere. And every one of the 120 points has exactly 12 nearest neighbours, all at the same distance, $1/\varphi$, arranged as an icosahedron.

::: figure ch05-shells.svg
The half of the 120 quaternions with real part $\ge 0$, seen through stereographic projection from $-1$. The point 1 sits at the centre, surrounded by shells: 12 points forming an icosahedron, 20 forming a dodecahedron, 12 forming a larger icosahedron, and 30 forming an icosidodecahedron. Grey lines join nearest neighbours.
:::

**Sam:** So you've got 120 points on a curved three-dimensional sphere, each with 12 equally spaced neighbours. That sounds like the corners of some kind of solid.

**Theo:** It is. Join each point to its 12 nearest neighbours and you get the edges of a four-dimensional regular solid: the **600-cell**, made of 600 tetrahedra. It's the four-dimensional cousin of the icosahedron, and it's the main character of the next chapter.

**Scooby:** Look at the journey this group has made. In Chapter 1 it was 60 turns of a die. In Chapter 3 it was 60 fractions on the Riemann sphere, carrying 120 matrices. Now those 120 are honest points of the 3-sphere: unit quaternions that form a group, sit in layers of 1, 12, 20, 12, 30, …, and are the corners of a four-dimensional solid. Same symmetry, three new costumes. The doubling, which looked like an accounting nuisance, is what pushed it into the fourth dimension.

**Mira:** And Hamilton carved all this into a bridge.

**Theo:** He carved the seed of it. The rest took another century and a half.

::: found
- **Quaternions** $q = a + bi + cj + dk$ obey $i^2 = j^2 = k^2 = ijk = -1$, so $ij = k = -ji$ and so on. Multiplication is associative but not commutative. Lengths multiply: $|pq| = |p|\,|q|$. The conjugate $\bar q$ satisfies $q\bar q = |q|^2$.
- No such multiplication exists in three dimensions: for example, $3 \times 5 = 15$ is not a sum of three squares.
- The unit quaternions form the **3-sphere**: two solid balls glued along their boundary spheres, or space plus a point at infinity. Together with the circle, it is the only sphere that is a group.
- **Rotations:** $v \mapsto q v \bar q$ rotates space by $\theta$ about $u$ when $q = \cos\frac\theta2 + \sin\frac\theta2\,u$. Every rotation comes from exactly two quaternions, $\pm q$: the 3-sphere is a **double cover** of the rotations. A full turn takes $q$ to $-q$; it takes two full turns to return. As matrices, the unit quaternions are Chapter 3's rotation matrices ($SU(2)$).
- **Hopf fibration:** the 3-sphere is a union of circles, one over each point of the ordinary sphere, any two linked once.
- The 60 icosahedral rotations lift to the **binary icosahedral group** of 120 unit quaternions. Its only element of order 2 is $-1$. By real part the counts are $1, 12, 20, 12, 30, 12, 20, 12, 1$. Each element has 12 nearest neighbours, at distance $1/\varphi$, arranged as an icosahedron: they are the corners of the 600-cell. The binary tetrahedral and octahedral groups have orders 24 and 48.
:::

## Try it yourself

1. **Warm-up.** Compute $(1 + 2i)(3j - k)$ and its length, and check that $|pq| = |p|\,|q|$. Then compute $(3j - k)(1 + 2i)$. [Hint](hints.html#h5-1)
2. **No three-dimensional numbers.** Show that a number of the form $8m + 7$ (such as 7, 15, 23) is never a sum of three squares. (Look at the possible remainders of a square when divided by 8.) [Hint](hints.html#h5-2)
3. **A quarter turn.** Find a unit quaternion for the quarter turn about the $k$-axis, and check with the sandwich that it sends $i \mapsto j$ and $j \mapsto -i$. [Hint](hints.html#h5-3)
4. **Order of elements.** Show that a unit quaternion with real part $\cos\alpha$ has $q^n = 1$ exactly when $n\alpha$ is a whole number of full turns. Use this to find the orders of the elements in each layer of the binary icosahedral group. (The script finds orders 1, 2, 3, 4, 5, 6 and 10.) [Hint](hints.html#h5-4)
5. **Stretch: the Hopf circles.** Show that if $q\,i\,\bar q = q'\,i\,\bar q'$ then $\bar q q'$ commutes with $i$, and that the unit quaternions commuting with $i$ are exactly $\cos t + i \sin t$. [Hint](hints.html#h5-5)

## Where this leads

We have now seen four-dimensional space from the inside, through the 3-sphere, and met 120 points in it that behave like the corners of a solid. Chapter 6 steps back and approaches four dimensions the way we approached three: by building shapes. A square is dragged into a cube, a cube into a **tesseract**. We'll learn to look at four-dimensional objects through their shadows and slices, find that four-dimensional space has exactly six regular solids, one more than ours, and meet the 24-cell and the 600-cell, built directly from the quaternions of this chapter.
