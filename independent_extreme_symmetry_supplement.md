# Symmetry of an independently given one-crest extreme solitary wave

**Audit supplement, not yet incorporated into a release.** This addresses
the symmetry and half-axis monotonicity input in §§1–2 of the sharp Froude
manuscript. It does not prove the later angle equation, speed ranking, or
certificate portability.

**Class.** Scale gravity and far depth to one. Assume a positive graph
height `eta` tending to one, smooth off its single possible corner at
`q=0`, with bed at zero. The relative streamfunction is harmonic, equals
0 on the bed and F on the surface, has continuous gradient up to the
closed fluid including the crest, and has uniform solitary velocity
limit `grad psi -> (0,F)`. Assume surface Bernoulli
`|grad psi|^2 + 2 eta = F^2 + 2`, and crest stagnation. Treat F>1 here;
F<=1 cannot challenge the proposed upper bound. No bifurcation hypothesis.

By the harmonic maximum principle and the far limits, `0 < psi < F`
inside. Hopf at all smooth free-surface points gives a strictly positive
outward normal derivative, hence no other stagnation. Bernoulli implies
the crest is the unique maximizer of eta. If eta had a value below one,
its global minimum m<1 would be attained at a smooth point. The
harmonic barrier `F y / m` is at least psi on both boundaries and on
taking the far limit. At the minimum, Hopf gives `psi_y > F/m`.
Bernoulli gives `F^2/m^2 < F^2+2(1-m)`, contradicting F>1. Likewise
an attained minimum m=1 would contradict the strict Hopf inequality
`psi_y > F`. Thus eta>1. Applying the maximum principle and Hopf to
`F y - psi` shows this function is positive inside and
`psi_y(q,0)<F`. On the smooth top and bed Hopf also gives
`psi_y>0`, while at the crest it is zero. The harmonic function psi_y
is strictly positive inside. Maximum principles on the unbounded
domain are taken on bounded truncations and then use the uniform far
limits. In particular the far discrepancy for the psi comparison
follows by integrating the uniform velocity convergence from the bed.

Use the inverse height H(q,p) for `p=psi/F` on the closed strip
0<=p<=1, with H continuous at the crest by strict interior invertibility
and continuity on the top. This inverse satisfies H(q,0)=0,
H(q,1)=eta(q), H>p for p>0, H_p(q,0)>1. In particular, on each compact
q interval there is a c>0 so that H(q,p)-p>=c p uniformly (use the
positive derivative at the bed and strict upper positivity). The far
limits imply H_p->1, H_q->0 uniformly; thus H(q,p)-p=o(p) uniformly.

For a plane q=l<0 let W(q,p)=H(2l-q,p)-H(q,p), q<l. The height equation
has flux
`J(a,b)=(a/b,-(1+a*a)/(2*b*b))`, with a=H_q and b=H_p>0:
`div J(grad H)=0`, and
`J_2=(H-1-F^2/2)/F^2` on the free surface. Reflection preserves both.
The difference obeys div(A grad W)=0 and top conormal
`(A grad W)_2=W/F^2`, with W=0 on the plane and bed. A is the integral
of DJ over the segment joining both gradients. DJ is symmetric positive
definite (first leading minor 1/b, determinant 1/b^4), and tends to I
when both waves are in their flat tails. At the sole singular point of
the reflected top, q=2l, W is strictly positive because eta(0) is the
unique maximum and 2l != 0. Its whole relative neighborhood may be
omitted in the comparison, with zero negative part there.

Two comparison tests. Set f=max(0,-W), vanishing on the vertical sides
of the piece under consideration. Integration gives
`integral A grad f dot grad f = F^(-2) integral_top f^2`.
On a far piece where A >= a0 I with a0>F^(-2), the bed trace
`f(q,1)^2 <= integral_0^1 f_p(q,p)^2 dp` forces f=0. On an
unbounded far component, cut off with width R, test by the cutoff
squared times f, and absorb the cross term using the strict a0 gap;
the remainder is O(1/R) from bounded W and bounded A. On a strip
of horizontal width s at a plane away from the crest, ellipticity
gives A>=a1 I. Integrating the derivative of p f^2 vertically and
then using horizontal Dirichlet Poincare gives
`integral_top f^2 <= ||f||^2 + 2||f|| ||f_p|| <= (s^2+s)||grad f||^2`.
Choose s so that `F^(-2)(s^2+s)<a1`. This avoids a corner lemma.
Both tests apply by standard weak truncation of the negative part.

Start with l sufficiently negative. Whenever the reflected point
lies in a fixed compact interval [-L,L], the original point is far
to the left; then compare H-p>=c p to H-p=o(p). Else both arguments
are in flat tails and the first test applies, the nonnegative cuts
being furnished by the compact interval or the reflection plane.
Suppose the supremum of positions reached while all previous planes
are ordered is l_*<0. Continuity gives W>=0 there. W is not identically
zero, since the unique maximizing crest is not fixed by this
reflection. The strong principle gives positivity in the interior,
while Hopf at any smooth top zero would contradict the zero
conormal. Positivity also holds at the reflected crest, as above.
On a bounded slab that stays away from the plane, top and interior
positivity and the strictly positive bed-normal derivative of W
give positivity for all close plane positions, using compactness
and factoring p near the bed. Select a fixed left vertical cut
sufficiently far so both tails are flat and use the far test to its
left. At the right end choose a narrow strip bounded by a vertical
cut just left of l_* and the moving plane; both arguments stay away
from the crest, and use the second test. This continues the ordering
to the right of l_*, a contradiction. Thus W>=0 at l=0.
Reflect the entire construction from the right to get the reverse
inequality, so H and eta are symmetric. Every plane l<0 had strict
top positivity away from its plane, so comparing the two points
with their midpoint as plane gives strict increase on q<0 and
hence strict decrease on q>0. This concerns independent extreme
waves directly.

**Scope checks before merging.** Match the uniform far-field velocity
and off-crest smoothness assumptions explicitly to the manuscript's
standard Euler class. These are not conclusions for general weak
free surfaces with multiple nonsmooth points. Check separately the
literature's slope estimate in the same class and the later weak angle
equation and arithmetic dependencies. Relevant published comparator:
Lokharu–Weber JFM §2, doi:10.1017/jfm.2026.11273, which includes
extreme waves and states the far-field velocity in (2.6).

## Bridge to the odd-angle equation

Strict monotonicity of eta from the comparison does not, by itself,
exclude isolated derivative zeros. On the right half of the physical
fluid, v=psi_x is harmonic and nonnegative on the free surface because
v=-psi_y eta', nonnegative on the other boundaries (zero at bed and
symmetry axis), and tends uniformly to zero at infinity. It is not
identically zero and hence is positive inside. If v vanished at an
off-crest top point, then eta'=0 there, and tangential differentiation
of Bernoulli would give 2 psi_y psi_xy=0. The top is horizontal and
psi_y>0 there, so its outward derivative of v is zero, contradicting
Hopf. Thus eta'<0 at every off-crest point on the right, as needed.

Let phi be the harmonic conjugate fixed by phi_x=psi_y and
phi_y=-psi_x, and set the complex strip coordinate
( phi+i psi )/F. Along a streamline its real coordinate has physical
horizontal derivative |grad psi|^2/(F psi_y)>0 and tends to one at
both ends. Thus the inverse conformal strip map Z exists globally,
with Re Z'>0 in its interior. It extends on the relevant smooth
boundary arcs, and the unique exceptional top point is the crest;
the potential is continuous there by the assumed velocity and the
local graph regularity. The analytic log Z' has bounded imaginary
part (absolute value < pi/2 in the interior), zero on the bed, and
top data -theta, odd by symmetry. On smooth upper arcs,
Q=|grad psi|=F/|Z'| and Bernoulli differentiated in the conformal
horizontal coordinate gives (Q^3)'=3F sin(theta). Integrate between
two crest-free points and take the left limit using Q(crest)=0:
J=Q^3/(3F) is the positive primitive of sin(theta) on the positive
half-axis, with finite limit F^2/3. As theta is bounded and positive
on that half-axis, and sin(theta)>=2 theta/pi for theta<=pi/2,
theta belongs to L1 and L2.

The bounded imaginary part has the unique Poisson extension of the
top data and zero bottom data on the strip. The isolated crest point
does not affect bounded Dirichlet uniqueness (harmonic measure has no
atom there); equivalently use the map to a half-plane and bounded
harmonic uniqueness from a.e. boundary data. Strip Fourier
Dirichlet-to-Neumann then gives top weak derivative -C theta, with
C symbol xi coth(xi). By Cauchy–Riemann this is the top tangential
derivative of Re log Z' on every smooth arc. Since on those arcs
Re log Z'=(1/3) log((F^2/3)/J), this proves
3 C theta=(log J)' off the crest, the stated input for the later
distributional weak-flux argument. Boundedness of the imaginary part
is what prevents inserting an undetected corner-origin harmonic term.
