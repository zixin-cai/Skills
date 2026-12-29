# Find the first step that changes the solution set

Preserve equation numbers. Decide whether the argument establishes a necessary condition, exhibits one feasible solution or enumerates all solutions. For each transition record the two lines, implication direction, conditions and branches lost or introduced. Give the smallest correction and identify later conclusions that survive.

| Operation | Hand check |
|---|---|
| Divide by a factor containing an unknown | Set the factor to zero in the preceding equation and solve that branch separately. Original denominator zeros stay excluded after cancellation. |
| Square, take roots or logs | Squaring generally gives only forward implication. Over the reals √(x²) = \|x\|. Prove log arguments positive and dimensionless. Test new candidates in the original equation. |
| Differentiate or truncate a series | Substitute back to recover constant constraints. Mark the small parameter, fixed quantities and remainder order. Check whether later subtraction cancels the leading retained term. |

## Can impulse be canceled in a one-dimensional elastic collision?

Two smooth hard spheres collide head-on. Sphere 1 starts on the left. Right is positive. Masses m₁ and m₂ are positive and the signed real velocities before and after impact are uᵢ and vᵢ. Assume perfect elasticity and negligible external impulse. Sphere 2 receives contact impulse J. The approach speed is g = u₁ − u₂ > 0.

1. **Impulse direction.** Sphere 1 receives −J and sphere 2 receives +J, so v₁ = u₁ − J/m₁ and v₂ = u₂ + J/m₂. J has units kg·m/s. Dividing by mass gives velocity.
2. **Equivalent transformations.** Set μ = m₁m₂/(m₁ + m₂). Substitution gives ΔK = −Jg + J²/(2μ) = 0, with both terms in joules. Factoring yields J[J/(2μ) − g] = 0, hence J = 0 or J = 2μg.
3. **Lost branch.** Division by J preserves equivalence only for J ≠ 0. J = 0 conserves momentum and kinetic energy, yet the separation rate v₂ − v₁ = −g < 0 would let the spheres interpenetrate. Nonpenetration rules out this branch. The other gives v₂ − v₁ = g, consistent with separation. Retain both if the question asks only for all solutions of the conservation equations.
4. **Independent checks.** Equal masses should exchange velocities. Hold u₁ fixed with u₂ = 0 and let m₂ approach infinity. Then μ → m₁, v₁ → −u₁ and v₂ → 0, as for a rigid wall. Relax the approach condition to g = 0 separately. The roots coincide and division by J fails.

If SymPy is available, assume positivity only for masses, declare velocities real and track approach separately. Factor ΔK and substitute each branch into both conservation laws. A symbolic property returning `None` is unknown. A solver returning `ConditionSet` leaves conditions unresolved. Substitution can eliminate extraneous roots. Completeness still requires tracing every branch from the original equations.

Adapted from K-Dense's [SymPy skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/sympy/SKILL.md) for assumptions, solution domains and root checking. The local checklist and collision example can be worked entirely by hand.

See [K-Dense-AI · MIT](../THIRD_PARTY_LICENSES/K-Dense-AI--scientific-agent-skills.txt) for license and attribution.
