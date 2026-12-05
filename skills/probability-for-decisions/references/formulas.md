# Formulas and worked examples

## Counting
- Permutations of k from n: n! / (n - k)!
- Combinations, n choose k: n! / (k! (n - k)!)
- Multinomial: n! / (k1! k2! ... km!)
- With repetition, choose k from n types: (n + k - 1) choose k
Example. 10 ad headlines, test 3 at a time with order not mattering: 120 sets.

## Rules
- P(not A) = 1 - P(A)
- P(A or B) = P(A) + P(B) - P(A and B)
- P(A and B) = P(A) P(B given A)
- Bayes: P(A given B) = P(B given A) P(A) / P(B)
Example. 1% of leads are fraud. The flag catches 95% of fraud and wrongly flags 5% of good leads.
P(fraud given flag) = 0.95 x 0.01 / (0.95 x 0.01 + 0.05 x 0.99) = 0.161. Only about 1 in 6 flags is fraud.

## Expected value and variance
- E(X) = sum of x p
- Var(X) = E(X^2) - E(X)^2, standard deviation is its square root.
- n independent plays: total mean n E(X), total standard deviation sqrt(n) s.
Example. A roof promo costs 200 per lead, 10% close, profit per job 3,000. EV per lead = 0.1 x 3,000 - 200 = 100. Positive.

## Binomial
- P(k successes) = (n choose k) p^k (1 - p)^(n - k)
- Mean n p, standard deviation sqrt(n p (1 - p))
- At least one in n tries: 1 - (1 - p)^n
Example. 5% reply rate, 40 messages: chance of at least one reply 1 - 0.95^40 = 0.87.

## Normal
- z = (x - mean) / sd
- 1.645 for 90%, 1.96 for 95%, 2.576 for 99% two sided.

## Inference
- Standard error of a proportion: sqrt(p (1 - p) / n)
- 95% interval: p plus or minus 1.96 SE
- Sample size for margin m at 95%: n = 1.96^2 p (1 - p) / m^2, use p = 0.5 if unknown.
- Difference of two proportions: SE = sqrt(p1 (1 - p1)/n1 + p2 (1 - p2)/n2)
- z test for the difference: (p1 - p2) / SE, using the pooled rate for SE under no effect.
- Chi squared: sum of (observed - expected)^2 / expected, degrees of freedom (rows - 1)(cols - 1).
Example. Survey of 400, 55% say yes. SE = 0.0249, margin about 4.9 points, interval 50% to 60%.
Example. Sample size for a 3 point margin: 1.96^2 x 0.25 / 0.0009 = 1,068.
Example A/B. Page A 40 of 1,000, page B 60 of 1,000. Pooled 0.05, SE 0.00975, z = 2.05, p about 0.04. Likely real, but the interval for the lift is wide, about 0.1 to 3.9 points.

## Monte Carlo in Python
import numpy as np
rng = np.random.default_rng(1)
sims = rng.binomial(n=40, p=0.05, size=100_000)
print((sims >= 1).mean())

## Common mistakes
1. Treating dependent events as independent.
2. Ignoring the base rate.
3. Reading a p value as the chance the result is true.
4. Stopping an A/B test early when it looks good.
5. Trusting a big biased sample over a small fair one.
6. Quoting a percent with no sample size or margin.
