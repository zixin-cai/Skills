# How much error can remain in a balanced heat equation?

These expected values follow directly from the discrete equations. Use one dimensionless homogeneous rod to check boundary implementation, discretization and model assumptions in turn. Length, cross-sectional area and conductivity are all 1. The sides are insulated. The target is the left-end temperature rise.

## Construct an exact solution

Choose the temperature rise $u(x)=1-x^4$ and derive its steady equation and boundaries.

$$
-u''=12x^2,\qquad 0<x<1,\qquad u'(0)=0,\quad u(1)=0.
$$

The left end is insulated and the right end is held at fixed temperature. Heat flux to the right is $q=-u'=4x^3$. The rod generates 4 units of heat, all leaving on the right. The left half generates $1/2$, so midpoint flux should be $1/2$. End checks alone can miss a misplaced source.

## Compare discrete and continuous solutions

Use $N$ equal intervals with $h=1/N$ and $x_i=ih$. The centered interior equation is

$$
2U_i-U_{i-1}-U_{i+1}=12h^2 x_i^2.
$$

Use the mirrored ghost value $U_{-1}=U_1$ on the left. The source vanishes there, so $U_0=U_1$. On the right $U_N=0$. The centered second difference of $x^4$ is $12x_i^2+2h^2$, giving the following solution to all discrete equations.

$$
U_i=1-x_i^4+h^2(x_i^2-1).
$$

Include generation in the last half-cell when computing right-end outflow. Approximating its source integral with the endpoint value gives $Q_h=(U_{N-1}-U_N)/h+6h$.

| Intervals | Left temperature rise | Absolute left error | Right outflow |
|---:|---:|---:|---:|
| 4 | 0.9375 | 0.0625 | 4.125 |
| 8 | 0.984375 | 0.015625 | 4.03125 |
| 16 | 0.99609375 | 0.00390625 | 4.0078125 |

Halving the step quarters the temperature error. Summing the interior equations gives $Q_h=4+2h^2$, exactly the total discrete generation by composite trapezoidal quadrature. The discrete balance residual is zero while generation still differs from the continuous value by $2h^2$. Using only the final slope misses $6h$ and suggests first-order accuracy.

## Change only the physical boundary

Suppose the right end loses heat to an environment at zero temperature rise through a finite transfer coefficient, $-u'(1)=8u(1)$. Total outflow remains 4, so the right temperature rise is $4/8=0.5$. The entire curve shifts up by 0.5 and the left value becomes 1.5. Even unlimited refinement of the fixed-temperature model yields only 1 on the left.

The 0.5 is the analytic difference between the two specified models. Identifying the better physical model requires boundary transfer information or independent thermometry. If the numerical solution matches the table but disagrees with observations, check right-end temperature and heat transfer before refining further.
