# Verify each step of a visual derivation

## Calculus · from secant to tangent

For f(x)=x², fix P=(1,1) and move Q=(1+h,(1+h)²). Draw the horizontal change h and directed vertical change Δy. Ask learners to predict the sign of the slope when approaching from the left.

1. At h=−0.5 both changes are negative and the slope is 1.5. Keep P and switch to h=0.5. Both changes are positive and the slope is 2.5. Show the extended lines side by side at matching aspect ratios.
2. Match the drawing's Δy and h to numerator and denominator. Reveal Δy/h = ((1+h)²−1)/h = (2h+h²)/h = 2+h. Canceling h requires h≠0.
3. Approach from both sides. At h=0 hide the collapsed triangle and label the limiting slope 2 and tangent y=2x−1 separately. Never evaluate the floating-point quotient at zero. If graphing the quotient, show a hole at (0,2) and identify the continuous extension separately.
4. Switch to f(x)=|x| at P=(0,0). The left and right slopes are −1 and 1. Smoothing them into a single tangent would obscure the distinction between converging points and converging directions.

For 1/x, split the domain at zero and clip each branch separately. Dropping only samples equal to zero can still connect across the asymptote. For high frequencies, halve the sampling interval and compare extrema and zero crossings. Subdivide by curvature if needed. If pixels are insufficient, shorten and label the interval.

## Physics · three views at one instant

[Open the experiment](../assets/oscillator.html). Keep x₀=0.8 m and v₀=0 m/s and set damping ratio ζ to 0. At 0.79 s the block has just crossed center, the phase point is near (0,−1.6) and the tangent slopes downward. At 1.57 s the block reverses on the left with nearly zero velocity. Set ζ to 1 and release from rest. It approaches equilibrium asymptotically from the right. With enough leftward initial velocity, even critical damping permits one crossing. Avoid generalizing from one set of initial conditions.

### From forces to phase trajectories

Take rightward displacement x as positive and velocity v=x′. Include only a linear spring and viscous damping, with mass m>0, stiffness k>0 and damping c≥0. In mx″+cx′+kx=0, set ω₀=√(k/m), α=c/(2m)=ζω₀. Substituting x=e^(−αt)u gives u″+(ω₀²−α²)u=0, u(0)=x₀, u′(0)=v₀+αx₀.

With C and S below, x=x₀C+(v₀+αx₀)S and v=v₀C−(ω₀²x₀+αv₀)S.

| Condition | C | S |
|---|---|---|
| ζ<1，d=√(ω₀²−α²) | e^(−αt) cos(dt) | e^(−αt) sin(dt)/d |
| ζ=1 | e^(−αt) | t e^(−αt) |
| ζ>1，d=√(α²−ω₀²)，A=e^((−α+d)t)，B=e^((−α−d)t) | (A+B)/2 | (A−B)/(2d) |

Use the repeated-root solution at critical damping to avoid division by zero. The example's ζ step of 0.01 reaches 1 exactly. For continuous high-precision inputs just above critical damping, use S=A·[−expm1(−2dt)]/(2d) to reduce cancellation. Without damping, E=(mv²+kx²)/2 is constant and nonzero energy traces an ellipse. Multiplying the equation of motion by v gives E′=−cv², explaining the progression to lower energy ellipses under positive damping. The axes have different units, so screen distance cannot measure energy.

### Adapt and validate

- Save a separate HTML copy. Update parameters, units, ranges and explanations before replacing `state(t)`. The timeline spans 12 s and `rate` sets trajectory samples per second. Display refresh selects the current frame. Equal arc-length steps would break synchronization at changing speeds. For numerical models, integrate with an independent time step and cache states for scrubbing so revisiting an instant adds no error.
- `X,V,T,Y` map data to SVG coordinates. Invert vertical coordinates for upward quantities. Project tangent endpoints in `draw` from data coordinates (t+δ,x+vδ). Update ticks, spring center, guides and tangent clipping when changing axis limits. Here |x₀|≤1 and |v₀|≤2 imply E≤4 J, so |x|≤√2 and |v|≤√8 fit the limits ±1.5 m and ±3 m/s.
- Compare analytic and numerical states. At m=1 kg, k=4 N/m, ζ=0, x₀=0.8 m and v₀=0, x=0.8 cos(2t), v=−1.6 sin(2t) and E=1.28 J. At t=π/4 the exact state is (0,−1.6). The slider at 0.79 s gives about (−0.007,−1.600) because of timing resolution. Zero initial conditions must stay at rest.
- Independently integrate (x′,v′)=(v,−4x−4ζv) with fourth-order Runge–Kutta, step 0.002 s, and compare at matching times every 0.1 s. The example covers 54 combinations of x₀∈{−1,0,1}, v₀∈{−2,0,2}, ζ∈{0,0.12,0.99,1,1.01,2}. Across 6,534 checks from 0 to 12 s, absolute displacement and velocity errors were each below 10⁻⁸ in m and m/s respectively. For a new model, repeat step refinement and reassess tolerance.
- After editing the inline script, extract all UTF-8 text between the sole pair of script tags including leading and trailing newlines. Base64-encode its new SHA-256 digest and replace the `script-src` digest in the content security policy. Preserve all other restrictions. See [MDN script hashes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src).
- Open the deliverable. At x₀ = −1 m, v₀ = 2 m/s and ζ = 0, check at 2.59 s that the tangent ends inside the plot without crossing the 3 s tick label. Test offline resources, keyboard adjustment, backward scrubbing while paused, replay at the end, reset, zero state and narrow screens. Inspect video frames around crossings and reversals. Check static symbols, ticks and line styles at print size. A storyboard or code alone cannot verify the rendered video.

## Sources and scope

Adapted from the [MIT release](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/LICENSE) of adithya-s-k/manim_skill. [manim-composer](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/skills/manim-composer/SKILL.md) informs storyboard questions, object continuity and gradual reveals. The [Manim Community skill](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/skills/manimce-best-practices/SKILL.md) guides shared parameters, moving points and domain splitting through [updaters](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/skills/manimce-best-practices/rules/updaters.md) and [graphing](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/skills/manimce-best-practices/rules/graphing.md). In Manim Community, one ValueTracker can drive both points and readings with linear physical time. Verify ManimGL interfaces separately. The independent derivation, experiment code and numerical checks require no Manim installation.
