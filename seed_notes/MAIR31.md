# MAIR31 Probability and Operations Research - core notes

## Probability
Axioms: 0 <= P(A) <= 1, P(S)=1, countable additivity for disjoint events.
Conditional probability P(A|B) = P(A and B)/P(B). Multiplication rule, total probability:
P(A) = sum_i P(A|B_i)P(B_i) over a partition {B_i}. Bayes theorem: P(B_j|A) = P(A|B_j)P(B_j)/P(A).
Independence: P(A and B) = P(A)P(B).

Random variables: discrete (pmf) vs continuous (pdf). CDF F(x)=P(X<=x).
Expectation E[X], variance Var(X)=E[X^2]-(E[X])^2. Moment generating function
M(t)=E[e^{tX}]; nth moment = nth derivative at t=0.

Standard distributions:
- Bernoulli(p); Binomial(n,p): mean np, variance np(1-p).
- Poisson(lambda): mean=variance=lambda; binomial limit for large n, small p, np=lambda.
- Geometric(p): mean 1/p; memoryless.
- Uniform(a,b): mean (a+b)/2, variance (b-a)^2/12.
- Exponential(lambda): mean 1/lambda; memoryless P(X>s+t|X>s)=P(X>t).
- Normal N(mu, sigma^2): Z=(X-mu)/sigma; 68-95-99.7 rule.
Central Limit Theorem: mean of n iid variables tends to normal for large n.
Joint distributions, marginals, Cov(X,Y)=E[XY]-E[X]E[Y], correlation in [-1,1].

## Linear Programming
Formulation: decision variables, objective, constraints, non-negativity.
Graphical method (2 vars): feasible region convex; optimum at corner point.
Standard form: max c'x s.t. Ax <= b, x >= 0; slack variables for equalities.
Simplex: entering variable = most negative z-row coefficient (max problems); leaving by
minimum ratio test; pivot. Degeneracy, unboundedness (no positive ratio), alternative
optima (zero z-row coefficient on a nonbasic variable).
Big-M and Two-Phase methods for >= and = constraints (artificial variables).
Duality: primal max <-> dual min; weak/strong duality; complementary slackness.
Dual simplex. Sensitivity analysis: ranges on c_j and b_i; shadow prices = dual values.

## Transportation and Assignment
Initial BFS: North-West Corner, Least Cost, Vogel's Approximation (penalty = difference
of two smallest costs per row/column). Optimality via MODI: u_i + v_j = c_ij on basic
cells, check c_ij - u_i - v_j on nonbasic. Basic cells must be m+n-1; add epsilon if
degenerate. Unbalanced: dummy row/column.
Assignment: Hungarian method - row/column reduction, cover zeros with minimum lines,
adjust by smallest uncovered element; maximisation via conversion.

## Queueing theory
M/M/1: rho = lambda/mu < 1. L = rho/(1-rho), Lq = rho^2/(1-rho), W = 1/(mu-lambda),
Wq = lambda/(mu(mu-lambda)). Little's law: L = lambda W. M/M/c and finite-capacity
M/M/1/K variants.

## PERT / CPM
CPM: forward pass (earliest), backward pass (latest); total float = LS-ES; critical
path = zero float. PERT: t_e=(a+4m+b)/6, variance ((b-a)/6)^2; project duration ~
normal with variances summed along critical path; probabilities via Z table.

## Game theory
Two-person zero-sum; saddle point when maximin = minimax. Mixed strategies for 2x2;
dominance to reduce matrices; graphical method for 2xn and mx2 games.
