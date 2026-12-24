# Guide to the proof and its numerical checks

The proof separates the physical question from the finite computations. Section 9 uses an upper estimate for every competing wave and an existence theorem only on the central interval. In particular, none of the existence or continuity results of Section 10 are premises of Theorem 1.1.

## Analytical dependencies

| Point to check | Hypotheses and where they enter | Conclusion |
| --- | --- | --- |
| Physical wave class, Sections 1 and 2 | Continuous velocity, uniform limits through the depth and smooth arcs give the boundary comparisons. The strong principle and boundary point lemma are used locally at smooth points. The reflected crest is excluded from the support of the negative part. The condition F > 1 supplies the coercive end estimate. | Elevation, symmetry and strict monotonicity, including for a wave given directly with a stagnation crest. |
| Conservation and conformal coordinates, Sections 2.3 and 2.4 | The two fluxes use the same relative velocity. Vertical monotonicity of the stream function gives a global strip coordinate. Bernoulli and nonnegative pressure give (2.2) through (2.5). | Any wave above the comparison threshold has crest parameter below 0.048. Its angle and cumulative speed satisfy the strip equation and the pressure inequality. |
| Equations at the crest, Lemma 3.1 | Test off the crest before taking limits. The odd convolution kernel is nonnegative. The lower bound (3.2) makes the logarithm locally square integrable. Odd tests can be cut off at zero in the first Sobolev norm. | No term supported at the crest is lost when differentiating the logarithm. |
| Terminal flux, Lemma 3.2 | The input is integrable and square integrable. Its primitive can have a nonzero limit. The proof controls the cutoff term and the kernel series separately. | Equation (3.3) controls the angle difference paired with the logarithmic ratio. |
| Crossings, Section 4 | Use the angle of the smaller cumulative value. The entropy vanishes at every crossing. The cap is used only for comparisons with a small trial angle. The lower envelope bounds the cumulative ratio wherever the differential inequality is integrated. | Proposition 4.1 gives uniqueness at fixed positive crest parameter. Proposition 4.2 bounds the speed even when one crest value is zero. |
| Rational comparisons, Sections 5 and 6 | Positive pole distances prevent poles on the strip. Positivity on the top and its reflection gives a single analytic logarithm. Polynomial coefficient tests control all nonnegative spatial arguments. | The strip equation is exact. All approximation error enters through one scalar relative error. |
| Linear inverse, Section 7 | Weighted square integrability gives an integrable primitive derivative. Pressure supplies (7.3). The multiplier estimates and the finite lower bounds for the central angle control both ends. The difference from an invertible constant operator is compact. | A uniform inverse norm of at most 12000, with injectivity and surjectivity proved separately. |
| Existence and curvature, Section 8 | A uniform complex neighborhood and a contraction on a common ball give a holomorphic correction. The reconstruction checks the graph, depth, stream function and Bernoulli condition. Cauchy estimates transfer the curvature sign. | One stationary speed in the central interval, attained by a physical regular wave. |
| Global quantifiers, Section 9 | The small unequal-crest interval, the overlapping finite cover and the momentum restriction exhaust the competing range. Uniqueness is applied only after a central solution with the same crest parameter has been constructed. | The maximum is global and equality fixes the wave up to translation. |
| Endpoint and continuation, Section 10 | The positive kernel gives a logarithmic mean at zero. The mixed harmonic extension controls the singular map. Supercriticality of the limit is proved before using a uniform exponential tail. | The rest of the supercritical family and uniqueness at the stagnating endpoint. |

## From the data to the inequalities

A file in `data/` specifies rational numbers by decimal strings. The entry `residues[i][j]` is the coefficient of power i of the parameter in the residue at pole j. The entry `cosine[i]` is the coefficient of the same power in the cosine polynomial. All array indices start at zero. The decimal inputs alone suffice for verification. Fitting the coefficients is separate from proving the inequalities.

| Function in [verify.py](verify.py) | Mathematical check |
| --- | --- |
| `read`, `one` | Input shapes, positive distances and domains, inward rounding of the two endpoint values, and outward rounding of the speed bound on each outer row. |
| `polynomials` | Product tree for (5.2), then the defect, pressure and angle polynomials in (5.4). |
| `disk`, `continuous_bounds` | The outer ellipse, interpolation, aliasing and derivative tails in (6.1) through (6.3). The central check also encloses complex parameters. |
| `center_geometry` | The two upper and three lower angle bounds in (6.4) and the lower bound on the cumulative value at 2.2. |
| `center_scalars` | Frequency, mass, crest derivative, curvature, signs at the two ends and the bracket around the comparison maximum. The speed enclosure includes the error in (8.4). |
| `combine` | Consecutive intersections, end coverage, the high-parameter restriction and the small-parameter error allowance in (4.5). |

[constants.py](constants.py) checks the numerical margins in the analytic estimates. [table.py](table.py) compares the complete replay with the reported results. The integer endpoint columns in [bounds.csv](bounds.csv) are scaled by 10^16 and the squared speed bound by 10^10. The central row has no outer speed bound because it is treated by the local existence and concavity argument.
