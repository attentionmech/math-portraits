---
number: 4
slug: ch04
title: The Mandelbrot Set
subtitle: infinite complexity from one rule
---

::: scene
Sam has found a calculator, typed in 0, and is pressing the same two keys over and over: square it, subtract one. The display flicks between 0 and −1. Mira, Theo and Scooby watch for longer than they would like to admit.
:::

## I · A calculator game

**Sam:** Square, subtract 1. Square, subtract 1. Zero, minus one, zero, minus one. Forever. Riveting.

**Theo:** Change the "subtract 1". Call the number you add $c$. The rule is: take $x$, replace it with $x^2 + c$, and repeat, starting from $x = 0$. Sam just did $c = -1$. Mira, try $c = 1$.

**Mira:** $0 \to 1 \to 2 \to 5 \to 26 \to 677$… It explodes.

**Theo:** $c = -2$?

**Mira:** $0 \to -2 \to 2 \to 2 \to 2$. Stuck at 2 forever. And $c = 0$ is boring: 0 forever. So some values of $c$ keep the numbers small and some make them run away. Where's the dividing line?

**Theo:** Find it.

**Mira:** On the positive side, $c = 1$ explodes. Try $c = 0.25$: $0, 0.25, 0.3125, 0.348, 0.371, \dots$ It creeps up, slower and slower, towards $0.5$, and never gets there. Try $c = 0.26$: it creeps up, slows down near $0.5$… and then gets through and explodes, after about thirty steps. So the edge is around $\tfrac14$.

**Theo:** Can you prove that every $c$ bigger than $\tfrac14$ escapes?

**Mira:** Each step changes $x$ to $x^2 + c$, so the step adds $x^2 - x + c$. Complete the square: $x^2 - x + c = (x - \tfrac12)^2 + (c - \tfrac14)$. If $c > \tfrac14$, that's always at least $c - \tfrac14$, a fixed positive amount. So every step adds at least the same positive amount, and the numbers grow without limit. And at exactly $c = \tfrac14$ the extra amount can shrink to zero, at $x = \tfrac12$, which is why the orbit gets stuck creeping towards $\tfrac12$.

**Theo:** And on the negative side, you found $-2$ survives. Just beyond, $-2.0001$ escapes. So for real $c$, the numbers stay bounded exactly when $-2 \le c \le \tfrac14$. (The left end is Exercise 4.1.)

::: note Toolbox · orbit
**Iterating** a rule means applying it again and again. The sequence you get, here $0, c, c^2 + c, \dots$, is the **orbit** of the starting point. An orbit can settle down, repeat in a **cycle**, wander forever without settling, or **escape** to infinity.
:::

**Sam:** All right, bounded or not. But inside that range, does it do anything interesting, or does it just sit still?

**Theo:** Ask the computer to run each orbit for a long time and plot where it ends up. Here it is.

::: figure ch04-bifurcation.svg
Top: for each real $c$ between $-2$ and $\tfrac14$, the values the orbit of 0 keeps visiting after it has settled. From the right: one value (a fixed point) until $c = -\tfrac34$; then two values (a 2-cycle); then four at $c = -\tfrac54$; then 8, 16, … and chaos. Inside the chaos there are calm windows, such as a 3-cycle starting at $c = -1.75$. Bottom: the Mandelbrot set of Part II, on the same scale. Each change in the top picture lines up with a feature of the bottom one.
:::

**Mira:** On the right, a single line: it settles to one number. At $-\tfrac34$ it splits into two: the orbit flips between two values, like Sam's $0, -1$. Then four, then eight. Faster and faster. Then a grey mess. And in the mess there are clean gaps where it calms down again.

**Theo:** That doubling, 1, 2, 4, 8, …, piles up at about $c = -1.4012$, and beyond it the orbit is chaotic for many values of $c$: it never repeats and never settles. The clean gap near $-1.75$ is a window where the orbit settles into a 3-cycle. All of that comes from "square and add".

**Scooby:** So one tiny rule already contains every behaviour you could ask for: settling down, repeating, chaos, and escape, all depending on a single dial $c$. And the dividing line between "stays" and "escapes" is easy on the real line: it's just the interval from $-2$ to $\tfrac14$. Now let $c$ be complex, and the dividing line stops being easy.

## II · Let $c$ be complex

**Theo:** From Chapter 3 you know complex numbers. Squaring a complex number squares its length and doubles its angle. Same game, same rule: $z \mapsto z^2 + c$, starting from $z = 0$. Try $c = i$.

**Mira:** $0 \to i \to i^2 + i = -1 + i \to (-1+i)^2 + i$. Now $(-1+i)^2 = 1 - 2i + i^2 = -2i$, so that's $-2i + i = -i$. Then $(-i)^2 + i = -1 + i$. And then $-i$ again. So $0, i, -1 + i, -i, -1 + i, -i, \dots$ It falls into a 2-cycle. Bounded.

**Theo:** Now let's draw a map: the complex $c$-plane, with $c$ coloured black if the orbit of 0 stays bounded. That black set is called the **Mandelbrot set**, $M$, after Benoît Mandelbrot, who made it famous around 1980.

::: note Toolbox · Mandelbrot set
The **Mandelbrot set** $M$ is the set of complex numbers $c$ for which the orbit $0, c, c^2 + c, \dots$ of $z \mapsto z^2 + c$ stays bounded. Its intersection with the real line is $[-2, \tfrac14]$.
:::

**Sam:** "Stays bounded" means forever. A computer can't run forever. How do you know when to stop?

**Theo:** That's the crucial question. Mira, suppose at some step $|z| > 2$, and also $|z| \ge |c|$. What can you say about the next step?

**Mira:** I need $|z^2 + c|$. Thinking of arrows: adding $c$ can shorten $z^2$ by at most the length of $c$. So $|z^2 + c| \ge |z|^2 - |c|$. And $|c| \le |z|$, so that's at least $|z|^2 - |z| = |z|\,(|z| - 1)$. Since $|z| > 2$, the factor $|z| - 1$ is bigger than 1. So the next value is longer than this one by a factor of more than 1. And then the same argument applies to the next step, with an even bigger factor.

**Theo:** So?

**Mira:** So once the orbit gets outside the circle of radius 2, as long as $|c| \le 2$, it's doomed: the lengths grow at least geometrically, off to infinity. And if $|c| > 2$, then the very first step is $z_1 = c$, already outside radius 2 and with $|z_1| \ge |c|$, so it's doomed too.

**Theo:** Which gives a test.

**Mira:** $c$ is in $M$ exactly when the orbit of 0 *never* leaves the disc of radius 2. And the whole of $M$ sits inside that disc. As soon as the orbit steps outside, I know for certain that $c$ is not in $M$, and I can stop.

::: note Toolbox · escape radius
If $|z_n| > 2$ at any step, the orbit escapes to infinity. So $M$ lies inside the disc $|c| \le 2$, and $c \in M$ exactly when $|z_n| \le 2$ for all $n$. The key fact is the arrow inequality $|a + b| \ge |a| - |b|$.
:::

**Scooby:** This is what makes the Mandelbrot set computable at all. "Stays bounded forever" sounds like it needs infinite time. The radius-2 theorem turns it into a one-sided test: escape is detected after finitely many steps, with certainty. Every coloured pixel in the pictures below is certainly outside $M$, rounding errors aside. The black pixels are the ones that haven't escaped *yet*, and that's the only place the computer is guessing.

::: figure ch04-orbits.svg
The orbit of 0 for four values of $c$, with the circle of radius 2 dashed. Inside $M$, the orbit can spiral into a fixed point, settle into a cycle of two or three points, or (not shown) wander forever without settling. Outside $M$, it leaves the circle and never returns.
:::

**Theo:** Here's the picture. Black for $M$. Outside, the colour says how quickly the orbit escaped: pale for fast, deeper and darker the longer it lingered.

::: figure ch04-mandelbrot.png
The Mandelbrot set. The horizontal axis is the real part of $c$, from about $-2.2$ to $0.9$, and the vertical axis is the imaginary part. The black set is $M$. Outside it, the colour shows how many steps the orbit of 0 takes to escape past radius 2: pale for fast, darker near the boundary, where the escape takes longer and longer.
:::

**Mira:** I expected a blob. It's a heart with a ball stuck to its left side, and balls stuck all around the heart, and smaller balls on those, and hairs coming off everything.

**Sam:** And the symmetry top-to-bottom?

**Mira:** If I replace $c$ by its mirror image $\bar c$, every number in the orbit gets mirrored too, because mirroring respects adding and multiplying. So $c$ and $\bar c$ have the same fate. The picture is symmetric in the real axis. (Exercise 4.2 checks it on $c = -i$.)

## III · The anatomy of a monster

**Theo:** Let's understand the heart first. For $c$ in that big heart-shaped region, what does the orbit do?

**Mira:** From the bifurcation picture, on the real line between $-\tfrac34$ and $\tfrac14$, it settles to a single number. A fixed point, where $z^2 + c = z$.

**Theo:** But a fixed point exists for *every* $c$, since that quadratic always has solutions. Settling into it is a different matter. When does a fixed point *attract* nearby points?

**Mira:** Take a point a small distance $h$ away from the fixed point $z^*$. One step sends $z^* + h$ to $(z^* + h)^2 + c = z^* + 2z^*h + h^2$. The $h^2$ is tiny, so the distance $h$ has been multiplied by about $2z^*$. If $|2z^*| < 1$, nearby points get pulled closer at every step: attracting. If $|2z^*| > 1$, they're pushed away.

**Theo:** Call that multiplier $\lambda = 2z^*$. Now turn it around: for which $c$ is there a fixed point with multiplier $\lambda$?

**Mira:** $z^* = \lambda/2$, and $c = z^* - (z^*)^2 = \frac{\lambda}{2} - \frac{\lambda^2}{4}$. So as $\lambda$ runs over all numbers with $|\lambda| < 1$, $c$ fills the region with an attracting fixed point. Its edge comes from $|\lambda| = 1$: $\lambda$ goes round the unit circle and $c$ traces $\frac{\lambda}{2} - \frac{\lambda^2}{4}$. At $\lambda = 1$, $c = \frac14$: the dent at the back of the heart. At $\lambda = -1$, $c = -\frac34$: where the ball is attached.

**Theo:** That curve is a **cardioid**, which means "heart-shaped" in Greek. Now the ball on the left: a 2-cycle, two points $a, b$ with $a \to b \to a$.

**Mira:** Both satisfy $z = (z^2 + c)^2 + c$, a degree-4 equation. The two fixed points also satisfy it, so dividing by $z^2 - z + c$ should leave the 2-cycle: $z^2 + z + c + 1 = 0$. So $a + b = -1$ and $ab = c + 1$. Over two steps a small distance gets multiplied by $2a$ and then by $2b$, so by $4ab = 4(c+1)$ in total. Attracting when $|4(c + 1)| < 1$, which means $|c + 1| < \frac14$. A disc of radius $\frac14$ centred at $-1$. That's the ball!

::: figure ch04-anatomy.svg
The anatomy of $M$. The white curves are computed from the formulas in the text: the main cardioid, where $z^2 + c$ has an attracting fixed point, and the disc $|c + 1| < \tfrac14$, where it has an attracting 2-cycle. Several bulbs are labelled with the period of the cycle their orbits settle into. On the far left, near $c \approx -1.7549$, sits a small copy of the whole set.
:::

**Theo:** Now look at all the other bulbs stuck to the cardioid. Each one is a region where the orbit settles into a cycle of some period. Here's a beautiful rule for which period. A bulb touches the cardioid at a point where $\lambda$ is on the unit circle, say at a fraction $p/q$ of a full turn. That bulb has period $q$.

**Mira:** So at $\lambda = -1$, half a turn, $\frac12$: period 2, the big ball. At a third of a turn: period 3. Those are the two bulbs at top and bottom. A quarter of a turn: period 4. And $\frac25$ of a turn should give a period-5 bulb, between the $\frac12$ and the $\frac13$ bulbs.

**Theo:** Look at the picture: between the period-2 and period-3 bulbs, the biggest bulb is period 5. Between 3 and 5? It's 8. Periods *add* when you go to the biggest bulb in between, the same way fractions do when you add tops and bottoms: between $\frac12$ and $\frac13$ sits $\frac{1+1}{2+3} = \frac25$.

::: note Checked by computer
For the fractions $\tfrac12, \tfrac13, \tfrac14, \tfrac15, \tfrac25, \tfrac38, \tfrac16, \tfrac37$, a point just inside the bulb at $\lambda = e^{2\pi i p/q}$ was iterated until it settled, and the period of the cycle was measured. It was $q$ every time.
:::

**Mira:** And the centres of the period-3 bulbs, where 0 itself comes back after exactly three steps: $c$, $c^2 + c$, $(c^2 + c)^2 + c = 0$. Expand and divide by $c$: $c^3 + 2c^2 + c + 1 = 0$. Three solutions. The computer says $-0.1226 \pm 0.7449i$, the top and bottom bulbs, and $-1.7549$…

**Theo:** …which is on the real line, inside the calm 3-window of the bifurcation picture, and in $M$ it's the centre of that little copy of the whole set on the far left. $M$ contains small copies of itself, attached by hairs, and copies of those, without end.

**Scooby:** So $M$ isn't a random splatter. The cardioid is where the orbit settles to one point, and every bulb is where it settles into a cycle, with the period written into where the bulb is attached: $p/q$ of the way round gives period $q$. The structure is arithmetic. The chaos lives only on the boundary, where all these regions crowd together.

## IV · Julia sets: fixing $c$, moving the start

**Theo:** So far we've always started at $z = 0$ and changed $c$. Turn it around: *fix* $c$ and change the starting point. Which starting points $z$ have bounded orbits?

**Mira:** For $c = 0$ the rule is just squaring. If $|z| < 1$, squaring shrinks it towards 0. If $|z| > 1$, it blows up. If $|z| = 1$, it stays on the circle, with the angle doubling each time. So the bounded starting points form the closed unit disc.

**Theo:** That set, the bounded starting points for a fixed $c$, is the **filled Julia set** $K_c$, after Gaston Julia, who studied these around 1918 without any computer. Its edge is the **Julia set**. For $c = 0$ it's a disc with a perfectly smooth edge. Here are some others.

::: figure ch04-julia-gallery.svg
Filled Julia sets $K_c$ (black) for six values of $c$. For $c = 0$ it is a disc. For $c = -1$, the "basilica", it's a chain of bubbles. For the centre of the period-3 bulb, the "rabbit", each bubble meets two others. For $c = i$, a branching tree with no inside at all. The fifth, from a period-5 bulb, has five bubbles meeting at every pinch point. The sixth, for a $c$ just outside $M$, has shattered into infinitely many separate specks.
:::

**Sam:** The first five are each one piece. The last one has fallen apart.

**Theo:** That's not a coincidence. It's the deepest fact in the subject:

> $K_c$ is connected (in one piece) if $c$ is in $M$, and it is a scatter of infinitely many separate points ("dust") if $c$ is not in $M$.

There is no in-between. The Mandelbrot set is a *map* of all the Julia sets: it tells you, for each $c$, whether that Julia set is in one piece.

**Mira:** But $M$ is defined by the orbit of one single point, 0. Why does one orbit decide the shape of the whole $K_c$?

**Theo:** Because 0 is the one special point of the map. Almost every number $w$ has two square roots, $\pm\sqrt{w - c}$, so $z^2 + c = w$ has two solutions. The map folds the plane over itself, two to one. The only exception is $w = c$, whose only solution is $z = 0$. That's the fold line, the crease.

**Mira:** I can see the crease mattering. If you unfold a region that contains the crease point $c$, the two halves stay joined at 0. If the region doesn't contain $c$, the two halves come apart.

**Theo:** Exactly. Now build $K_c$ by unfolding. Start with a huge disc $D$ that certainly contains $K_c$. The points that stay in $D$ for one step form the unfolding of $D$. The points that stay for two steps are the unfolding of *that*, and so on. $K_c$ is what's left after infinitely many unfoldings.

**Mira:** Each unfolding stays in one piece as long as the region being unfolded contains $c$. And the region at stage $n$ contains $c$ exactly when the orbit of $c$, which is the orbit of 0 from its first step on, hasn't left $D$ yet. If the orbit of 0 never escapes, every stage is one piece, nested inside the last, and what's left at the end is one piece. If it escapes at some stage, from then on every piece splits in two, then four, then eight…

**Theo:** …and what's left is dust.

::: note A simplification
"Each stage stays in one piece" and "pieces nested forever leave one piece" both need care when made precise, for instance about what "region" means when the regions get complicated. The full argument is due to Pierre Fatou and Gaston Julia (1918–1919). It is the source of the dichotomy: connected if $c \in M$, dust if not.
:::

**Scooby:** Here is the whole idea in one breath. The map $z^2 + c$ folds the plane in two, with a single crease at 0. A Julia set is what survives unfolding the plane infinitely many times. If the crease point's orbit stays put, every unfolding keeps things joined, and the Julia set is one piece. If the crease point's orbit escapes, the unfolding eventually cuts everything in half, and in half again, forever, and you get dust. That's why one orbit, the orbit of 0, decides everything, and why the Mandelbrot set is a catalogue of Julia sets.

::: widget mandel
:::

**Mira:** Playing with that: if I pick $c$ deep inside the period-3 bulb, I get rabbits. Inside the 2-ball, basilicas. Near the edge of $M$, the Julia set looks a lot like the bit of the Mandelbrot set around $c$.

**Theo:** That last observation is real, and for many boundary points it's a theorem (Tan Lei, 1990): zoom in on $M$ at certain boundary points $c$, and you see the Julia set $K_c$.

## V · Infinite complexity

**Theo:** So far we've only looked at $M$ from a distance. Let's zoom in.

::: figure ch04-zoom.svg
Zooming in on the boundary of $M$ near $c \approx -0.7436 + 0.1318i$, in "seahorse valley" between the cardioid and the period-2 bulb. Each panel magnifies the white square in the one before by a factor of 10. The detail never runs out.
:::

**Mira:** It never smooths out. Every time you zoom, there's more: spirals, seahorses, more little copies of the whole set.

**Sam:** Or the computer is drawing noise because it's run out of precision. Why should I believe any of this is real, and not an artefact of rounding errors?

**Theo:** Two answers. First, the colours outside are trustworthy: an orbit that left radius 2 is guaranteed to escape, and rounding errors can be controlled with careful arithmetic. Second, the important facts are theorems, not pictures. Adrien Douady and John Hubbard proved in 1982 that $M$ is **connected**: one piece, even though the pictures make the little copies look like islands. They're all joined to the main body by hairs too thin to draw. And Mitsuhiro Shishikura proved in 1998 that the boundary of $M$ has **dimension 2**.

**Mira:** Dimension 2? The boundary is a curve. Curves have dimension 1.

**Theo:** Here's what dimension means. Take a line segment and shrink it by a factor of 2. You need 2 copies to rebuild the original. A square needs 4 copies, $2^2$. A cube needs 8, $2^3$. The dimension is the power. For very rough sets the count doesn't have to be a whole power, and the dimension can be a fraction. Shishikura proved that the boundary of $M$ is so wrinkled that, by this measure, it's as "thick" as a two-dimensional area.

::: note A simplification
The "copies" count is the intuition behind fractal dimensions. Shishikura's result is about the **Hausdorff dimension**, a careful version of it. Whether the boundary of $M$ actually has positive *area* is still unknown.
:::

**Sam:** And is everything about $M$ known now?

**Theo:** Far from it. The biggest open question has a name: **MLC**, "the Mandelbrot set is locally connected". Roughly, it asks whether the hairs and filaments are joined in a tame way at the very finest scales. If it's true, a lot of the structure we saw, the bulbs, periods and copies, would describe $M$ completely. It has been open for forty years.

**Mira:** Where does the Riemann sphere come in? We spent a whole chapter on it.

**Theo:** Look at the map near $\infty$. Put $w = 1/z$, so $w$ small means $z$ huge. Then one step sends $w$ to $\frac{1}{z^2 + c} = \frac{w^2}{1 + cw^2}$, which is roughly $w^2$. Near $w = 0$, which is near $\infty$, the map squares distances: it pulls points in ferociously. On the Riemann sphere, $\infty$ is a fixed point that swallows everything near it.

**Mira:** So "escaping" just means falling into the north pole. The Julia set is the frontier between the points the north pole captures and the points it never gets.

**Scooby:** Step back and look at the whole chapter. We took the simplest non-trivial rule there is: square, add a constant, repeat. Asking only "does it stay or does it go?" produced an object with infinitely many bulbs whose periods follow the arithmetic of fractions, infinitely many copies of itself, a boundary rougher than any curve, and open problems that the best mathematicians in the world haven't cracked. Complexity doesn't need complicated rules. It needs repetition.

**Sam:** Fine. I'll stop pressing buttons on the calculator.

**Theo:** Don't. That's how this all started.

::: found
- **Iterating** $z \mapsto z^2 + c$ from $z = 0$ gives the **orbit** of 0. The **Mandelbrot set** $M$ is the set of $c$ for which this orbit stays bounded. On the real line, $M$ is the interval $[-2, \tfrac14]$.
- **Escape radius:** if ever $|z_n| > 2$, the orbit escapes to $\infty$. So $M$ lies in the disc $|c| \le 2$, and escape can be detected for certain in finitely many steps.
- **Anatomy:** the **main cardioid** $c = \frac{\lambda}{2} - \frac{\lambda^2}{4}$ ($|\lambda| < 1$) is where there is an attracting fixed point. The disc $|c + 1| < \frac14$ is where there is an attracting 2-cycle. The bulb attached at $\lambda = e^{2\pi i p/q}$ has period $q$. The centres of the period-3 bulbs solve $c^3 + 2c^2 + c + 1 = 0$.
- The **filled Julia set** $K_c$ is the set of starting points whose orbits stay bounded, for fixed $c$. **Dichotomy:** $K_c$ is connected if $c \in M$, and dust (a Cantor set) if $c \notin M$. The reason is that 0 is the only point where the map fails to be two-to-one.
- **Theorems:** $M$ is connected (Douady–Hubbard, 1982). Its boundary has Hausdorff dimension 2 (Shishikura, 1998). Whether $M$ is locally connected (MLC) is open.
- On the Riemann sphere, $\infty$ is a fixed point that attracts everything near it. Escaping means falling into it.
:::

## Try it yourself

1. **The left end.** For $-2 \le c \le \tfrac14$, let $\beta = \tfrac12\bigl(1 + \sqrt{1 - 4c}\bigr)$. Show that if $-\beta \le x \le \beta$ then $-\beta \le x^2 + c \le \beta$. Conclude that the orbit of 0 stays bounded, so that $M \cap \mathbb{R} = [-2, \tfrac14]$. [Hint](hints.html#h4-1)
2. **Mirror images.** Compute the first few points of the orbit of 0 for $c = -i$ and compare with $c = i$. Explain why $M$ is symmetric under $c \mapsto \bar c$. [Hint](hints.html#h4-2)
3. **The 2-ball.** Fill in Mira's calculation. Show that $(z^2 + c)^2 + c - z = (z^2 - z + c)(z^2 + z + c + 1)$. Deduce that the 2-cycle points have product $c + 1$, and that the 2-cycle attracts exactly when $|c + 1| < \tfrac14$. [Hint](hints.html#h4-3)
4. **Period three.** Show that 0 returns to itself after exactly three steps when $c^3 + 2c^2 + c + 1 = 0$. Show that this cubic has exactly one real root, and locate it between $-1.76$ and $-1.75$. [Hint](hints.html#h4-4)
5. **Stretch: chaos made exact.** For $c = -2$, write a starting point in $[-2, 2]$ as $x = 2\cos\theta$. Show that one step gives $2\cos 2\theta$. Use this to explain why the orbit of almost every starting point in $[-2, 2]$ wanders forever without settling, and why $K_{-2}$ is the segment $[-2, 2]$. [Hint](hints.html#h4-5)

## Where this leads

We have now used the complex numbers to turn a sphere (Chapter 3) and to iterate on it (this chapter). Both times, the rotations hid a strange "two for one": every rotation of the Riemann sphere came with two matrices, $M$ and $-M$. In Chapter 5 we follow that clue. Complex numbers are the arithmetic of turning in a plane. Is there an arithmetic of turning in *space*? William Rowan Hamilton searched for one for over a decade, and found it in 1843 on a walk along a canal in Dublin. He was so excited he carved it into a bridge. His **quaternions** live in four dimensions, their unit-length ones form a 3-dimensional sphere, and the 120 matrices from Chapter 3 will reappear as 120 points on it.
