---
name: probability-for-decisions
description: Probability and statistics for business decisions, our own summary built on the lesson plans of two HarvardX courses on edX, Data Analysis Basic Probability and Statistics (FC1x, Fat Chance) and Data Science Inference and Modeling (PH125.4x, uses R). Use when judging odds and risk in a deal or campaign, computing expected value, reading a survey or poll, checking a margin of error or sample size, running an A/B test on ads or landing pages, testing whether a result is real or luck, using Bayes to update a belief (lead scoring, fraud, diagnosis), simulating outcomes with Monte Carlo, explaining variance and the normal curve, or spotting misleading statistics in a pitch, report or news post. Pairs with finance-theory-mit for valuation and risk and with data:statistical-analysis for heavy analysis. Never invents data.
---

# Probability for decisions

Source map. Lesson structure from HarvardX FC1x and PH125.4x on edX, audited free by Rafael. All wording here is ours, no course text copied. Lesson lists in references/courses.md, formulas and worked examples in references/formulas.md.

Hard rules
1. Never invent data, rates or sample sizes. Use the client's numbers or mark an assumption.
2. Always give a range, not just a point. Say the margin of error or interval.
3. Say what the number means in plain words, for example 1 in 20 chance.
4. Correlation is not cause. Say what else could explain it.
5. Text written for Rafael or in his name follows his no-symbol style rule.

## Part 1. Counting, the base of every probability
1. Multiplication principle. If one choice has a ways and the next has b, together there are a times b.
2. Subtraction principle. Count what you do not want and take it away from the total. Often easier.
3. Order matters, permutations. Order does not matter, combinations, n choose k.
4. Multinomials split items into several groups. Repetition allowed uses stars and bars.
Business use. How many ad variants, menu combos, roof material mixes, or password options there are.

## Part 2. Probability rules
1. Probability equals favourable outcomes over equally likely outcomes, only when they are truly equally likely.
2. Not rule. P of not A equals 1 minus P of A. At least one questions are easier this way.
3. Or rule. Add, then subtract the overlap.
4. And rule. Multiply, only if independent. If not, use conditional probability.

## Part 3. Expected value, the key decision tool
1. Expected value is the sum of each outcome times its chance.
2. A bet, offer or project with negative expected value loses money over many tries, however good it looks once. Slot machines and many promotions are built this way.
3. Pick the strategy with the best expected value, then check the variance, the spread of outcomes, before committing money you cannot lose.
4. Iterated games. Over many rounds the average converges to the expected value, but the spread of the total grows with the square root of the rounds. A small edge needs many rounds.
5. Gambler's ruin. Even a fair game ruins the player with less money. Size bets so one bad run cannot end the business.

## Part 4. Conditional probability and Bayes
1. P of A given B equals P of A and B over P of B.
2. Monty Hall lesson. New information changes the odds; switching wins two thirds of the time.
3. Bayes. Posterior is proportional to prior times likelihood. Start from the base rate.
4. Base rate trap. A 99 percent accurate test for something rare still gives mostly false alarms. Applies to fraud flags, lead scoring and medical tests.
5. Hierarchical or shrinkage idea. Pull extreme small sample results toward the group average. A new ad with 3 of 5 conversions is not a 60 percent ad.

## Part 5. Bernoulli trials and the normal curve
1. Bernoulli trial, one yes or no event with chance p. Repeat n times and count successes, binomial.
2. Mean n p, variance n p times 1 minus p.
3. For large n the count is close to normal. About 68, 95 and 99.7 percent within 1, 2 and 3 standard deviations.
4. Use the normal curve to ask how surprising a result is, as a z score.

## Part 6. Inference, from a sample to the truth
1. Parameter is the true value. Estimate is what the sample says. They differ by chance and by bias.
2. Standard error of a proportion equals square root of p times 1 minus p over n.
3. Central limit theorem. Averages of many draws are close to normal, so intervals work.
4. Margin of error at 95 percent is about 2 standard errors. Quadruple the sample to halve it.
5. Confidence interval. If repeated many times, 95 percent of such intervals hold the truth. It is not a 95 percent chance this one does.
6. p value. The chance of a result this extreme if nothing is going on. Small p means unlikely to be luck alone, not that the effect is big or important.
7. Bias beats size. A huge poll with a biased sample is still wrong. Check who answered and who did not.
8. Polling versus forecasting. A poll measures today; a forecast adds a model of change and error.
9. Aggregating several polls or sources cuts random error but not shared bias. Model a house effect per source.
10. Small samples use the t distribution, wider than normal.
11. Association tests. Chi squared checks whether two categories are linked, such as channel and conversion.

## Part 7. Monte Carlo
When the maths is hard, simulate. Draw random outcomes thousands of times and read the share that hits the target. Use for deal risk, cash flow ranges, campaign results and project timelines. Show the code and the seed.

## Playbooks
A/B test. Decide the metric, sample size and stop rule before starting. Compare the two rates with a confidence interval for the difference. Do not stop the moment it looks good.
Survey or review data. Check who was asked, response rate, wording, and the margin of error before quoting any percent.
Lead scoring. Start from the base rate of closed deals, update with each signal using Bayes.
Pitch check. Ask for the sample size, the base rate, the time window and what was left out.

References
1. references/formulas.md
2. references/courses.md
