# Numerical checks for physical models

Specify the decision quantity, units, location, time, extraction method and required precision. Compare meshes at the same physical coordinate or fixed region and time steps at the same physical instant or event. For a growing corner peak, inspect idealized point loads, geometric singularities and local mesh resolution. If reporting stress at a fixed distance, still explain whether the requested peak is identifiable.

## From equations to a checkable result

1. **State equations and constraints.** Separate states, derivatives, sources and outward normal fluxes. Check dimensions and initial compatibility with boundaries. For steady conduction with only flux conditions, check generation against net outflow in each connected component. Imbalance precludes steady state. Even with balance, a linear constant-coefficient problem needs a temperature reference per component. In statics, check rigid-body freedom before adding restraints that could hide imbalance.
2. **Match the dynamics.** For nonstiff initial values, try adaptive explicit integration with component-scaled absolute tolerances. Compare implicit methods if rapid decay forces tiny explicit steps. Locate impacts or load switches and integrate piecewise. In long conservative oscillations, check energy drift and zero crossings because phase errors can accumulate at stable energy.
3. **Check balances independently.** Over one interval compare storage change, inputs, outputs and dissipation. In statics, sum forces and moments about a common point. Check transfer direction and magnitude across a section or subdomain for canceling local errors. Near zero totals, report absolute residuals with units or normalize by an independent characteristic scale.
4. **Isolate error sources.** Tighten iterative tolerances with fixed discretization until the target changes acceptably little. Then refine time and space separately, keeping the other error small and respecting stability limits. Label simultaneous refinement as a joint change. With adaptive integration vary tolerances or internal step limits. Denser output times alone cannot test step error.
5. **Assess sufficiency.** Compute errors against analytic special cases where possible. Otherwise compare at least three systematic refinement levels. Preserve all values and investigate reversals, plateaus, noise or unstable order. The final two-level change supplies no error bound. Ask whether material assumptions, simplified boundaries or measurement uncertainty change the conclusion. Test models with independent observations separate from fitting data.

Give reproducible parameters, discretization, target, error evidence and remaining limitations. Label derivations that were never run. For bias despite conservation and convergence, see the [one-dimensional heat example](heat-balance.md).

## Read-only three-level check

Hold the target fixed and vary one step size. Enter approximations from coarse to fine. For the [rod temperatures](heat-balance.md), run the [refinement checker](../scripts/check_refinement.py) from the skill directory.

```bash
python3 -B scripts/check_refinement.py 0.9375 0.984375 0.99609375 --ratio 2
```

Let d₁ and d₂ be successive changes with a constant step reduction ratio r. For a leading error near C·hᵖ and shrinking changes of the same sign, estimate p = log(|d₁/d₂|) / log(r). The conditional limit is the finest value plus d₂ / (rᵖ − 1). The example gives p = 2 and limit 1 even if the physical boundary assumption is wrong.

For values rounded to two decimal places add `--resolution 0.01`. The script skips extrapolation when changes are unresolved, reverse direction or fail to shrink. Three levels give one estimate. With more levels compare successive windows. Confirm the geometric step sequence independently because results alone cannot establish it. Changes to sample size, fitting iterations, output frequency or physical conditions do not justify this model. Extrapolation gives a conditional estimate without an error bound. See [NASA's spatial convergence tutorial](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html).

Adapted from [femis · The femis Authors · Apache-2.0](https://github.com/test1card/femis-skill/blob/c0b4fee9e13c49ca1455c5c288bdf64091834b39/SKILL.md#L95-L102). This version retains fixed-location comparisons, global and local balances and independent physical estimates, and adds time integration diagnostics and an original heat example.

See [test1card · Apache-2.0](../THIRD_PARTY_LICENSES/test1card--femis-skill.txt) and [test1card · NOTICE](../THIRD_PARTY_LICENSES/test1card--femis-skill-NOTICE.txt) for license and attribution.
