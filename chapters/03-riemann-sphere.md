---
number: 3
slug: ch03
title: The Riemann Sphere
subtitle: where infinity is just another point
---

::: scene
Mira has been quiet all through her coffee. When she finally speaks, it is with the air of someone confessing a long-held grudge. Scooby, notebook open, looks up.
:::

## I · Numbers that turn

**Mira:** At school we were told that $i$ is "the square root of $-1$", and that it's an *imaginary* number. I never believed in it. Nothing squared is negative. It felt like a trick to make the homework come out right.

**Theo:** Good. Then let's not start with $i$. Start with $-1$. Picture the number line. What does *multiplying by $-1$* do to it?

**Mira:** It flips it. 3 goes to $-3$, $-2$ goes to 2. Everything swaps sides of zero.

**Theo:** Imagine doing that flip as a motion instead of a jump. The number line is sitting in a flat plane. Can you move it so that 3 ends up at $-3$, 1 at $-1$, and so on, without lifting it out of the plane?

**Mira:** Spin it half a turn about 0. 180°. Then everything lands on its opposite.

**Theo:** So multiplying by $-1$ is a half-turn. And multiplying by $-1$ twice is two half-turns…

**Mira:** …which is a full turn, so you're back to the start. That's why $(-1) \times (-1) = 1$. I like that. It's the first time that rule has made sense to me.

**Theo:** Now the question that kept you up at night. Is there a move which, done *twice*, gives a half-turn?

**Mira:** A quarter turn! Do a quarter turn twice and you've done a half-turn. So "the number whose square is $-1$" is just… a quarter turn. It's not imaginary at all. It's a rotation.

**Theo:** That's the whole secret. The quarter-turn number is called $i$. It only looks impossible if you insist that numbers live on a line. Let them live in the plane and there's plenty of room.

**Scooby:** So the problem was never with $-1$. It was with the number line. On a line, the only moves that keep 0 fixed and are rigid are "leave it" and "flip it", so you can't halve a flip. In the plane, a flip is a half-turn, and half of a half-turn is a quarter-turn. $i$ is simply the name of that quarter-turn.

**Theo:** So a number is now a point of the plane, or the arrow from 0 to that point. The point you reach by going $a$ steps right and $b$ steps up we write $a + bi$. Adding works the way you'd expect: put the arrows tip to tail.

**Mira:** And multiplying by $i$ turns an arrow a quarter turn. So $i \cdot (a + bi)$ should be the arrow turned 90°. The point $(a, b)$ turned a quarter turn is $(-b, a)$. So $i(a + bi) = -b + ai$. And if I just multiply out with $i^2 = -1$, I get $ai + bi^2 = -b + ai$. The same!

**Theo:** Now the general rule. Multiplying by an ordinary positive number, like 3, stretches every arrow by a factor of 3. Multiplying by $i$ turns every arrow by 90°. So what should multiplying by an arrow of length $r$ at angle $\theta$ do?

**Mira:** Stretch by $r$ and turn by $\theta$. So when I multiply two numbers, the lengths *multiply* and the angles *add*.

::: figure ch03-arrows.svg
Numbers as arrows. Left: multiplying by $i$ turns every arrow a quarter turn, so $1 \to i \to -1 \to -i \to 1$. Middle: multiplying $z$ by $w$ multiplies their lengths and adds their angles. Right: the five numbers with $z^5 = 1$ sit at the corners of a regular pentagon.
:::

**Sam:** Two rules for the same operation. Either they disagree somewhere, or one of them is redundant.

**Theo:** Fair. Let's check they agree.

::: compute
Multiply out $(a + bi)(c + di)$ using only $i^2 = -1$. You get $(ac - bd) + (ad + bc)\,i$. If lengths really multiply, the squared length of the product must equal the product of squared lengths:
$$(ac - bd)^2 + (ad + bc)^2 \;=\; (a^2 + b^2)(c^2 + d^2).$$
Expand both sides and check. Then try $(1+i)(1+i)$: lengths $\sqrt2 \cdot \sqrt2 = 2$, angles $45° + 45° = 90°$, so the answer should be $2i$.
:::

**Mira:** Left side: $a^2c^2 - 2abcd + b^2d^2 + a^2d^2 + 2abcd + b^2c^2$. The middle terms cancel, leaving $a^2c^2 + b^2d^2 + a^2d^2 + b^2c^2$, which is exactly the right side. And $(1+i)^2 = 1 + 2i + i^2 = 2i$. They agree.

::: note Toolbox · complex numbers
A **complex number** $z = a + bi$ is a point (or arrow) in the plane, with $i^2 = -1$. Its **length** $|z| = \sqrt{a^2 + b^2}$ and its **angle** (measured from the positive real axis) describe it equally well. **Multiplying** multiplies lengths and adds angles. The **conjugate** $\bar z = a - bi$ is the mirror image in the horizontal axis, and $z\bar z = |z|^2$.
:::

**Theo:** One more thing before we leave the plane. Which numbers satisfy $z^5 = 1$?

**Mira:** Lengths multiply, so $|z|^5 = 1$, which means $|z| = 1$. Angles add, so five times the angle must be a whole number of turns: 0°, 72°, 144°, 216°, 288°. Five arrows of length 1, evenly spaced. A regular pentagon.

**Theo:** Call the one at 72° $\varepsilon$, the Greek letter epsilon. The five are $1, \varepsilon, \varepsilon^2, \varepsilon^3, \varepsilon^4$. And multiplying the whole plane by $\varepsilon$…

**Mira:** …turns everything by 72°. That's the turn about a corner of the icosahedron. Chapter 1's rotations are hiding inside multiplication.

## II · Where is infinity?

**Theo:** Now a map that will lead us somewhere unexpected: $z \mapsto 1/z$. What does it do?

**Mira:** Since $z \times (1/z) = 1$, with length 1 and angle 0, the length of $1/z$ must be $1/|z|$ and its angle must be minus the angle of $z$. So it turns lengths upside down and mirrors the angle. Numbers on the unit circle stay on the unit circle. Numbers inside go outside and vice versa. Numbers close to 0 go very far away.

**Sam:** And 0 itself goes nowhere. You can't divide by zero.

**Theo:** Watch what happens *near* 0. Take $z$ tiny, approaching 0 from any direction you like. What does $1/z$ do?

**Mira:** It runs away. Further and further, in some direction, which depends on which direction $z$ came from.

**Theo:** So here's an idea. Add *one* extra point to the plane, call it $\infty$, and declare it to be "far away in every direction". Then define $1/0 = \infty$ and $1/\infty = 0$. Now $z \mapsto 1/z$ is a perfect one-to-one correspondence: every point, including the new one, has exactly one partner.

**Sam:** One point for every direction at once? The plane runs off to infinity north, east, south and west. That sounds like many infinities, not one.

**Theo:** Here's a picture that settles it. Take a ball of radius 1 sitting with its centre at 0, so that the plane cuts it along the equator. From the north pole $N$, shine a ray through any other point $P$ of the sphere. Where the ray hits the plane, call that point $z$.

::: figure ch03-stereographic.svg
**Stereographic projection**, seen from the side. Each point $P$ of the sphere is joined to the north pole $N$, and the line continued until it meets the plane. Points of the southern half land inside the unit circle, points of the equator stay where they are, and points near $N$ land very far out. The south pole lands on 0.
:::

**Mira:** The south pole goes to 0, straight down. The equator stays put. Points just below $N$ shoot off to the far reaches of the plane, in all directions. And going the other way, if I walk off to infinity in the plane, in *any* direction, my point on the sphere climbs up towards $N$. So all the directions to infinity lead to the same place: the north pole.

**Sam:** …So the "one point at infinity" is just the north pole.

**Theo:** Exactly. The plane plus one point is a sphere. It's called the **Riemann sphere**, after Bernhard Riemann. And from Chapter 2 you know which closed surface it is: $\chi = 2$.

::: compute
In coordinates, the sphere point $(X, Y, Z)$ (with $X^2 + Y^2 + Z^2 = 1$) goes to
$$z = \frac{X + iY}{1 - Z}.$$
Check: the south pole $(0, 0, -1)$ gives $z = 0$. A point on the equator ($Z = 0$) gives $|z| = \sqrt{X^2 + Y^2} = 1$. And as $Z \to 1$, $|z| \to \infty$.
:::

::: note Toolbox · Riemann sphere
The **Riemann sphere** is the plane of complex numbers with one extra point, $\infty$. **Stereographic projection** matches it with an ordinary sphere: the south pole is 0, the north pole is $\infty$, the equator is the unit circle. Two classical facts: circles on the sphere become circles or straight lines in the plane (a line is a circle through $\infty$), and angles between curves are preserved.
:::

::: figure ch03-polar-grid.svg
The same pattern of cells on the plane and on the sphere. Each ring is $\sqrt2$ times the size of the one inside it. On the sphere, the cells crowd towards the south pole (the centre of the plane) and grow towards the north pole (far out in the plane). The cells stay roughly square at every scale, because stereographic projection preserves angles.
:::

**Theo:** Now let's look at $z \mapsto 1/z$ again, but on the sphere. If $z$ comes from the point $(X, Y, Z)$, where does $1/z$ come from?

**Mira:** $1/z = \frac{1 - Z}{X + iY}$. Multiply top and bottom by $X - iY$: the bottom becomes $X^2 + Y^2$, which is $1 - Z^2 = (1 - Z)(1 + Z)$. So $1/z = \frac{(1 - Z)(X - iY)}{(1 - Z)(1 + Z)} = \frac{X - iY}{1 + Z}$. That's the formula for the point $(X, -Y, -Z)$!

**Theo:** And what motion of the ball sends $(X, Y, Z)$ to $(X, -Y, -Z)$?

**Mira:** $X$ stays, $Y$ and $Z$ change sign… that's a half-turn about the $X$-axis. The axis goes through the points $1$ and $-1$ on the equator. So $1/z$, the "dangerous" division, is just *turning the ball upside down*. Of course 0 and $\infty$ swap: the south pole and north pole trade places.

**Scooby:** This is the point of the whole construction. In the flat plane, $1/z$ looks violent: it tears 0 off to nowhere and squeezes the far distance into a point. On the sphere it is the gentlest thing imaginable: a rigid half-turn of a ball. The violence was an artefact of looking at the ball through a flat window. Add the single point $\infty$, and division becomes a rotation.

::: figure ch03-inverse.svg
Turning the ball over, seen in the plane. Every straight line is a circle through $\infty$. The half-turn $z \mapsto 1/z$ moves $\infty$ to 0, so lines become circles through 0. The vertical line at distance $c$ becomes the circle of radius $1/(2c)$ centred at $1/(2c)$.
:::

**Mira:** And multiplying by $\varepsilon$ was a 72° turn of the plane about 0, so on the sphere it's a 72° turn about the axis through 0 and $\infty$, the south and north poles. So some formulas are rotations of the ball. Which ones?

## III · Fractions that turn the sphere

**Theo:** Both of our rotations, $\varepsilon z$ and $1/z$, are fractions of a particular kind:
$$z \;\mapsto\; \frac{az + b}{cz + d},$$
with four complex numbers $a, b, c, d$ such that $ad - bc \ne 0$. They're called **Möbius transformations**. Do one, then another. What do you get?

**Mira:** Let me try. First $z \mapsto \frac{ez + f}{gz + h}$, then $w \mapsto \frac{aw + b}{cw + d}$. Substitute and clear the small fractions by multiplying top and bottom by $gz + h$:
$$\frac{a(ez + f) + b(gz + h)}{c(ez + f) + d(gz + h)} = \frac{(ae + bg)\,z + (af + bh)}{(ce + dg)\,z + (cf + dh)}.$$
Another Möbius transformation. So they form a group, like Chapter 1's rotations.

**Theo:** Look at the bookkeeping. Write each map's four numbers in a little square:
$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} e & f \\ g & h \end{pmatrix} = \begin{pmatrix} ae + bg & af + bh \\ ce + dg & cf + dh \end{pmatrix}.$$
That rule, rows into columns, is called **matrix multiplication**. It's not an arbitrary convention. It's exactly what you get when you do one Möbius map after another.

::: note Toolbox · matrix
A **matrix** here is a square of four numbers. The product of two matrices is defined by "row times column", as above. It is precisely the rule for composing the corresponding Möbius maps. The number $ad - bc$ is the **determinant**.
:::

**Sam:** Multiply $a$, $b$, $c$, $d$ all by 7 and the fraction doesn't change. So the same map has lots of matrices.

**Theo:** Right. To tidy up, we can scale so that $ad - bc = 1$. Then how many matrices are left for each map?

**Mira:** If I scale by $\lambda$, the determinant gets multiplied by $\lambda^2$. To keep it equal to 1, I need $\lambda^2 = 1$, so $\lambda = 1$ or $-1$. Each map has exactly *two* tidy matrices: $M$ and $-M$.

**Theo:** Remember that "two". It's going to matter.

**Scooby:** So every Möbius map carries a matrix, and doing one map after another is multiplying the matrices. Composition is arithmetic. The price is a little ambiguity: each map is written by two matrices, one the negative of the other. For now that's a nuisance. In Chapter 5 it becomes a doorway into the fourth dimension.

**Mira:** Are all Möbius maps rotations of the ball?

**Theo:** Try $z \mapsto 2z$.

**Mira:** It doubles every distance from 0. Points inside the unit circle move outward, so on the sphere everything slides up from the south pole towards the north pole. The equator gets pushed into the northern half. That isn't rigid at all: it's a squeeze, not a turn.

**Theo:** Right. Möbius maps are exactly the moves of the sphere that send circles to circles without mirroring anything. The rotations are a special family among them, and it can be shown that they are exactly the maps
$$z \mapsto \frac{az + b}{-\bar b z + \bar a}, \qquad \text{with } |a|^2 + |b|^2 = 1.$$

::: note Taken on trust
That every rotation of the ball is a Möbius map of this form, and every such map is a rotation. The proof is a careful calculation with stereographic projection. For the 60 rotations of the icosahedron we check it by computer in this chapter's script.
:::

**Mira:** Check $1/z$. Its matrix is $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, with determinant $-1$, not 1. Hmm. If I scale by $i$ I get $\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$, with determinant $0 - i^2 = 1$. Then $a = 0$ and $b = i$, and the bottom-left should be $-\bar b = -(-i) = i$. Yes! And $|a|^2 + |b|^2 = 1$. It has the rotation form.

**Theo:** Notice what you just found. To write a rotation in the tidy form, you needed $i$ itself. The "imaginary" number is built into how a ball turns.

## IV · The icosahedron in formulas

**Theo:** Time to bring back the die. Put an icosahedron inside the Riemann sphere, with its twelve corners on the sphere, two of them at the poles: at 0 and at $\infty$. Where are the other ten?

**Mira:** The turn by 72° about the vertical axis is a symmetry, and in formulas it's $z \mapsto \varepsilon z$. So the five neighbours of the south pole form one orbit under multiplication by $\varepsilon$: some number $r$ and then $r\varepsilon, r\varepsilon^2, \dots$, all on a circle around 0. The five neighbours of the north pole make another circle further out. And opposite corners of the icosahedron are opposite points of the sphere…

**Theo:** The opposite point of $z$ on the sphere is $-1/\bar z$. You can check that with the projection formula, as you did for $1/z$.

**Mira:** Then each outer corner is $-1/\bar z$ for some inner corner $z$. Taking $-1/\bar z$ turns the length $r$ into $1/r$, so if the inner ring has radius $r$, the outer one has radius $1/r$. I don't know $r$ yet.

**Theo:** Felix Klein wrote them down; they are the heart of his 1884 book on the icosahedron. The inner five are $\varepsilon^k/\varphi$ and the outer five are $-\varepsilon^k\varphi$, for $k = 0, 1, 2, 3, 4$. Here $\varphi$ is the golden ratio again, from the icosahedron's coordinates in Chapter 1.

::: figure ch03-klein-icosahedron.svg
The icosahedron drawn on the Riemann sphere (right) and stereographically projected onto the plane (left). Its corners are $0$, $\infty$, the five numbers $\varepsilon^k/\varphi$ on the circle of radius $1/\varphi \approx 0.618$, and the five numbers $-\varepsilon^k\varphi$ on the circle of radius $\varphi \approx 1.618$. Edges become arcs of circles, and the five edges ending at $\infty$ become straight rays.
:::

**Mira:** So the inner ring has radius $1/\varphi$ and the outer has radius $\varphi$, which is $1/(1/\varphi)$, as it should be. And the minus sign turns the outer ring by half of 72°, 36°, so each outer corner sits between two inner ones. That's the zigzag band around the middle of a twenty-sided die.

::: compute
Check that the inner ring sits at the right height. With the projection formula run backwards, a point with $|z| = r$ is at height $Z = \frac{r^2 - 1}{r^2 + 1}$. Put $r = 1/\varphi$, use $\varphi^2 = \varphi + 1$, and show that $Z = -1/\sqrt5$. That matches the icosahedron with corners at the poles: its two rings of five lie at heights $\pm 1/\sqrt5$.
:::

**Theo:** Now the symmetries, as formulas. You already have one.

**Mira:** $z \mapsto \varepsilon z$, the 72° spin. And something should swap the two poles. Try $z \mapsto -1/z$: it sends $\varepsilon^k/\varphi$ to $-\varphi\varepsilon^{-k}$, which is in the outer ring. It sends $-\varepsilon^k\varphi$ to $\varepsilon^{-k}/\varphi$, which is in the inner ring. And $0 \leftrightarrow \infty$. So it's a symmetry! With these two I can make all 60.

**Sam:** Can you? Both of them send the pair $\{0, \infty\}$ to itself.

**Mira:** …So everything I build from them also keeps the pair $\{0, \infty\}$ together: the south and north poles either stay or swap. That's the stabiliser of one axis: 5 spins, times 2 for "swap or not". Only 10. I've rebuilt the symmetries of a pentagon, the dihedral group of order 10, not the icosahedron.

**Theo:** A good wrong guess, and orbit–stabiliser killed it. You need a symmetry that moves the axis. Klein's choice is a half-turn about a different axis:
$$T(z) = \frac{\sin 36° - \sin 72° \cdot z}{\sin 36° \cdot z + \sin 72°}.$$
It has real coefficients and it swaps corners in a way you'd never guess. Together, $z \mapsto \varepsilon z$ and $T$ produce all 60 rotations of the icosahedron as Möbius maps.

::: note Checked by computer
This chapter's script checks that $T$ sends the twelve corners to themselves, that $T(T(z)) = z$, that $\varepsilon z$ and $T$ generate a group of exactly 60 maps, and that all 60 have the rotation form $(az + b)/(-\bar b z + \bar a)$.
:::

::: widget riemann
:::

**Mira:** Does the icosahedron have a formula of its own, not just its rotations?

**Theo:** Here's one I find astonishing. The eleven corners other than $\infty$ are exactly the solutions of
$$z^{11} + 11\,z^6 - z = 0.$$

**Mira:** Integer coefficients? From a shape full of golden ratios? Let me at least check part of it. Factor out $z$: $z(z^{10} + 11z^5 - 1) = 0$. So $z = 0$ is one solution: the south pole. For the rest, put $w = z^5$: $w^2 + 11w - 1 = 0$, so $w = \frac{-11 \pm \sqrt{125}}{2} = \frac{-11 \pm 5\sqrt5}{2}$. Then for the inner ring, $z^5 = (\varepsilon^k/\varphi)^5 = 1/\varphi^5$, since $\varepsilon^5 = 1$. Is $1/\varphi^5$ equal to $\frac{-11 + 5\sqrt5}{2}$? That's about $\frac{-11 + 11.18}{2} = 0.09$, and $1/\varphi^5 = 1/11.09 \approx 0.09$. Yes!

**Theo:** And the outer ring gives the other root, $-\varphi^5$. So the die is the solution of an equation.

**Scooby:** Notice how far we've travelled. In Chapter 1 the icosahedron was a solid you could hold. Now it is twelve points on the Riemann sphere, its 60 symmetries are 60 fractions, and its corners are the roots of a polynomial with integer coefficients. Klein used exactly this to solve the general equation of degree five, the quintic. There is no formula built only from arithmetic and roots (square roots, cube roots, fifth roots…), but there is one if you also allow "icosahedral functions". The same group $A_5$ that blocks the old formula provides a new one.

::: note Taken on trust
That every quintic equation can be reduced to the "icosahedral equation" and solved with it. This is the subject of Klein's *Lectures on the Icosahedron* (1884). We won't need the details.
:::

::: figure ch03-tiled-plane.png
The plane coloured by the 120 triangles of Chapter 1's sphere tiling, seen through stereographic projection. Every one of the 60 rotations of the icosahedron becomes a Möbius map that carries this picture exactly onto itself. Near the centre the triangles are tiny; far out they become huge, and all of them meet at $\infty$.
:::

**Sam:** Sixty rotations, sixty fractions. And each fraction has two tidy matrices, $M$ and $-M$. So 120 matrices for 60 maps. Surely you'd throw half of them away.

**Theo:** That's exactly what I want you *not* to do. Those 120 matrices form a group of their own. In Chapter 5 we'll see that each of them can be read as a single point in four-dimensional space, and the 120 points are the corners of one of the most beautiful objects in four dimensions: the 600-cell. The sign you wanted to throw away is the door to the fourth dimension.

**Sam:** And outside of icosahedra, does anyone use the Riemann sphere?

**Theo:** All of complex analysis lives on it. And here's one from physics. When you travel at nearly the speed of light, the stars in the sky appear to shift: they crowd towards the direction you're heading. Picture the sky as a sphere around you. The way it gets distorted is exactly a Möbius transformation of the Riemann sphere. Einstein's relativity and Möbius's fractions are the same mathematics.

**Mira:** I came in not believing in $i$.

**Theo:** And now?

**Mira:** Now I think $i$ is just what it costs to turn a ball.

::: found
- **Complex numbers** are points of the plane, $z = a + bi$, with $i^2 = -1$. Multiplying multiplies lengths and adds angles. $i$ is a quarter turn and $-1$ a half-turn. The solutions of $z^n = 1$ form a regular $n$-gon.
- Adding a single point $\infty$ to the plane gives the **Riemann sphere**. **Stereographic projection** $z = (X + iY)/(1 - Z)$ identifies it with a round sphere: 0 is the south pole, $\infty$ the north pole, the unit circle the equator. Circles go to circles (or lines), and angles are preserved.
- $z \mapsto 1/z$ is a half-turn of the sphere about the axis through $\pm 1$. $z \mapsto \varepsilon z$ (with $|\varepsilon| = 1$) is a spin about the axis through 0 and $\infty$. The opposite point of $z$ is $-1/\bar z$.
- **Möbius transformations** $z \mapsto (az + b)/(cz + d)$, with $ad - bc \ne 0$, form a group. Composing them is **matrix multiplication**. With determinant 1, each map has exactly two matrices, $\pm M$.
- The rotations of the sphere are exactly the Möbius maps $z \mapsto (az + b)/(-\bar b z + \bar a)$ with $|a|^2 + |b|^2 = 1$.
- **Klein's icosahedron:** corners at $0$, $\infty$, $\varepsilon^k/\varphi$, $-\varepsilon^k\varphi$, where $\varepsilon$ is the 72° arrow. Its 60 rotations are Möbius maps generated by $z \mapsto \varepsilon z$ and Klein's half-turn $T$. Its finite corners are the roots of $z^{11} + 11z^6 - z$. The 60 maps carry 120 matrices.
:::

## Try it yourself

1. **Warm-up.** Compute $(1 + 2i)(3 - i)$ with the rule $i^2 = -1$. Check that its length is the product of the lengths $\sqrt5$ and $\sqrt{10}$. [Hint](hints.html#h3-1)
2. **Cube roots of 1.** Find the three solutions of $z^3 = 1$. If $\omega$ is the one at 120°, show that $1 + \omega + \omega^2 = 0$, first by a picture (three arrows tip to tail) and then by algebra. [Hint](hints.html#h3-2)
3. **A circle from a line.** Show that the Möbius map $z \mapsto \frac{z - i}{z + i}$ sends every real number to a point on the unit circle. Where do $0$, $i$ and $\infty$ go? Which half of the plane lands inside the circle? [Hint](hints.html#h3-3)
4. **The height of the ring.** Finish the Compute card from Part IV: show that $|z| = 1/\varphi$ corresponds to height $Z = -1/\sqrt5$. Then check that the angle between the south pole and an inner-ring corner, seen from the centre, is about 63.4°, the angle subtended by an edge of the icosahedron. [Hint](hints.html#h3-4)
5. **Stretch: rotations respect opposites.** Let $A(z) = -1/\bar z$ be the opposite-point map. Show that every rotation $R(z) = (az + b)/(-\bar b z + \bar a)$ satisfies $R(A(z)) = A(R(z))$. Then show that $z \mapsto 2z$ does *not*. Why is that what you'd expect? [Hint](hints.html#h3-5)

## Where this leads

The Riemann sphere is a stage, and in Chapter 4 we put the simplest possible play on it. Take $z \mapsto z^2 + c$ and do it again, and again, and again. Some starting points fly off to $\infty$, the north pole, and some stay forever in a bounded region. The boundary between the two fates is the Mandelbrot set: an object of infinite complexity drawn by a rule a child could follow. After that, Chapter 5 takes up the "two matrices for every rotation" that Sam wanted to throw away, and follows it into four dimensions.
