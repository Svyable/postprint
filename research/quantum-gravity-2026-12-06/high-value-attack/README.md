# High-value attack: radiative stability and absorptive curvature response

2026-12-06; research draft 0.1. Same-author analytical deductions and executed checks, NOT independent review, historical novelty, or quantum gravity resolution. Continuation of ../README.md (R173–R175), Project 100 handoff https://github.com/Svyable/100/issues/441. No paper-catalog or evidence-state change.

## R176 — Stable scalar quartics obstruct one-loop mass-supertrace preservation

Assume n canonically normalized real scalars with positive-definite real symmetric squared-mass matrix X, homogeneous quartic V4(phi)=lambda_ijkl phi_i phi_j phi_k phi_l/24 >=0 everywhere and not identically zero, fully symmetric real lambda, no scalar cubic, gauge or Yukawa interactions. Fermions are free spectators in a fixed flat background. Use dimensionful MS-like parameters and t=log(mu). The established one-loop formula is 16 pi^2 dX_ij/dt=lambda_ijkl X_kl. See Haber and Ferreira, EPJC (2025), Eq. (2.4), with loop factors restored, https://doi.org/10.1140/epjc/s10052-025-14148-3; also Luo et al., https://arxiv.org/abs/hep-ph/0211440.

Let S4=Tr(X^2)-sum_f n_f m_f^4. For the spectral cancellation of the free quadratic determinants, S4=0 is necessary (coefficient of proper-time s^2). At the stated order the free fermion masses do not run. Thus
16 pi^2 beta_S4=2 lambda_ijkl X_ij X_kl.
Let Z be an auxiliary mathematical Gaussian with covariance X (not a physical field fluctuation). Wick contraction gives E[V4(Z)]=lambda_ijkl X_ij X_kl/8. Hence beta_S4=E[V4(Z)]/pi^2>0 at one loop. Strict positivity follows from full support of the Gaussian and the continuity and nonzero nonnegative quartic. This is a tangent-space obstruction to the cancellation surface for arbitrary stable quartic mixing, including negative cross coefficients. If V4=0 or positivity/positive-definite X is dropped, strict positivity need not hold. It is not a proof about the fully interacting vacuum energy or all-loop running, and not an exclusion of Yukawa-coupled, supersymmetric or dynamical metric theories.

Example: V4=(phi1^2-phi2^2)^2, X=diag(1,4), lambda1111=lambda2222=24, lambda1122=-8. Scaled mass betas (-8,88), scaled S4 beta 688, E[V4]=43. Thus one mass beta is negative but cancellation still fails. An off-diagonal covariance check uses X=[[2,1],[1,3]], V4=(2phi1-phi2)^4; scaled beta_S4=2352. The checked examples do not prove the general theorem; the Wick identity does.

## R177 — Curvature-logarithm trade-off beyond a bounded coupling budget

Independent free matter packages, each two real scalars and one Majorana with common squared mass x_i in [a,b], 0<a<b; xi_i is the common scalar nonminimal coupling. Define w_i=1/2-2xi_i, delta_i=xi_i-1/6=1/12-w_i/2. Require sum_i w_i=sum_i x_i w_i=0. Define I=sum_i w_i x_i log(x_i/mu^2), G_ind^-1=I/(2pi), and D=max_{x in [a,b]} (affine endpoint chord of x log x minus x log x), as in R173. |I|<=D sum|w_i|/2.

In the free one-loop heat-kernel normalization before the common overall prefactor, the R^2 coefficient of a real scalar is delta_i^2/2, independent of mass, and that of a minimally coupled Majorana in the Weyl/Euler/R^2 basis is zero up to total derivatives. The Weyl-squared weight of a package is 1/24. Thus c_R=sum delta_i^2=N/144+sum w_i^2/4 (using sum w_i=0), c_C=N/24. Cauchy-Schwarz gives
c_R >= N/144 + I^2/(N D^2) >= |I|/(6D).
Equivalently c_R >= c_C/6+I^2/(24 c_C D^2); if I>0 then c_R>=pi/(3D G_ind).
This removes the need for a bound on individual xi in the previous Weyl-only budget result. Minimization over real N>0 is a lower bound, not a claim of attainability for integer multiplicities. It concerns the logarithmic heat-kernel weight, NOT a renormalized local R^2 coefficient, particle pole, or ghost. The induced coefficient can be shifted by finite gravitational matching terms.

Sources: Vassilevich, Heat kernel expansion: user's manual, https://arxiv.org/abs/hep-th/0306138 (general a4 coefficient); Frolov, Fursaev, Zelnikov https://arxiv.org/abs/hep-th/9607104 (induced gravity antecedent). The algebraic trade-off is a candidate application of elementary inequalities, historical novelty unverified.

## R178 — Positive absorptive spin-zero response is unavoidable

Use the spectral normalization of Mottola, Gravitational Vacuum Polarization: Decoupling and the Conformal Anomaly, https://arxiv.org/abs/2607.18180, Eqs. (113a), (115), agreeing with Anderson, Molina-Paris and Mottola https://arxiv.org/abs/gr-qc/0209075. For one real scalar and timelike squared invariant s,
rho_S(s)=theta(s-4x) sqrt(1-4x/s) [x-3 delta s]^2/(24 pi^2).
This is the spin-zero projector response, not the trace-trace Wightman density with a different factor of three. Independent sectors add; free physical fermions have nonnegative spectral weights. Drop the fermions for a lower bound.

With two scalars per package, for s>4b,
rho_S,total(s) >= sqrt(1-4b/s)/(12 pi^2) sum_i (x_i-3s delta_i)^2.
By delta_i=1/12-w_i/2 and the two moment conditions the cross term vanishes:
sum_i (x_i-3s delta_i)^2 = sum_i (x_i-s/4)^2 + (9s^2/4) sum_i w_i^2.
Therefore
rho_S,total(s) >= sqrt(1-4b/s)/(12 pi^2) [ N(s/4-b)^2 + 9 s^2 I^2/(N D^2) ].
This lower bound is on a nonlocal absorptive response; finite local metric counterterms are polynomials and do not cancel its two-particle cut. It is not a prediction for actual particle masses, and the spin-zero channel is not evidence of a new elementary scalar graviton. The bound applies to free independent matter on the specified background.

For Euclidean Q^2>=0 define the matched dispersive form factor F_S(Q^2)=Q^2 integral_0^infty rho_S(s)/[s^3(s+Q^2)] ds (local terms through four derivatives subtracted as in Eq. 115). Let L_S=F'_S(0)=integral rho_S(s)/s^4 ds, derivative with respect to Q^2. Each pair of scalars contributes exactly
L_i=(16/105-32 delta_i/5+96 delta_i^2)/(768 pi^2 x_i).
Proof: substitute u=4x_i/s, obtaining integral_0^1 sqrt(1-u)(u-12delta_i)^2 du/(768 pi^2 x_i). The three beta integrals are 2/3,4/15,16/105. Since x_i<=b, replace each inverse x_i by 1/b in the positive integral. Sum (u-12delta_i)^2=N(u-1)^2+36 sum w_i^2, using sum w_i=0. Thus
L_S,total >= N/(2688 pi^2 b)+I^2/(8 pi^2 b N D^2).
Fermion terms again only increase the left hand side. The spectral gap in the matter cut also implies, for Q^2>0,
L_S,total/(1+Q^2/(4a)) <= F_S(Q^2)/Q^2 <= L_S,total.
This follows by replacing s/(s+Q^2) by its lower and upper bounds in the positive moment integral. It controls the relative error of the first dispersive Taylor term below threshold; it does not constrain arbitrary higher-dimension local matching operators or establish stability of the full dynamical metric propagator.

## Reproduction and limitations

Run node check.js. Its check() function was actually executed in a JS isolate before committing the exact function source and output. The two sample tensor contractions use integer arithmetic within the exactly representable JS Number range. The 448 balanced spectra include both signs, pure triples and unions with a second balanced triple. Spectral/logarithm/quadrature tests are floating-point with explicit tolerances, not exact certificates or independent proof. The unstable-quartic negative control illustrates why the sign premise matters. Original three-package results: I=0.261624071882274, D=0.2636392165047874, c_R=0.3958333333333333, lower bound 0.34909042851480226; scalar-pair L_S=0.0026021350610525985 vs bound 0.0014235021186733323, Simpson 0.0026021350610526146 (normalized masses 1,2,3). See results.txt for all reported values.

## Next high-value decision

Do not spend more time tuning free spectra to cancel local divergences. They fail the quartic-only stability test and inevitably leave positive nonlocal response. The next concrete candidate should correlate boson and fermion mass renormalization (e.g. massive Wess-Zumino matter, with explicit curved-background improvement terms and matching), checking both curvature moments and not presuming flat-space supersymmetry protects curved-space gravity. Separately solve the full matched spin-two/spin-zero inverse propagator for specified local gravitational coefficients, including branch cuts and possible poles; no derivative-truncation ghost inference. The present results neither derive those coefficients nor quantize the metric. An independent reviewer must check the normalizations, proofs and prior art before promotion.
