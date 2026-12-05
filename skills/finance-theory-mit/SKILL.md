---
name: finance-theory-mit
description: Finance theory playbook, our own summary built on the structure of three free MIT OpenCourseWare courses (15.401 Finance Theory I by Andrew Lo, 15.433 Investments by Reto Gallati, 18.S096 Topics in Mathematics with Applications in Finance). Use when valuing a business, property, project or deal; choosing a discount rate; building or checking NPV, IRR, payback or DCF; pricing bonds, loans, leases or annuities; judging risk and return, diversification, CAPM beta, Sharpe ratio; explaining options, forwards, futures and swaps; reading a portfolio or fund pitch; spotting bad finance claims; or explaining finance in plain words to clients in finance, real estate, health or international business. Pairs with ai-solution-architect for ROI work and with the finance:* and carta skills for accounting and cap tables. Not personal investment advice and never a trade.
---

# Finance theory playbook

Source map. Course structure from MIT OCW, licence CC BY-NC-SA 4.0. The text here is our own wording of standard finance theory, no MIT text copied. Links in references/courses.md. Rafael studies these himself; there is no certificate.

Hard rules
1. Never give personalised investment advice or tell someone to buy or sell. Explain the method, show the numbers, let the human decide.
2. Never invent inputs. Every cash flow, rate and growth figure comes from the client or is labelled as an assumption with a low, base and high case.
3. Show the formula, the inputs and the result, so anyone can recheck.
4. State the currency, the period (monthly or yearly) and whether figures are nominal or real. Mixing them is the most common error.
5. Anything written for Rafael or in his name follows his no-symbol style rule.

## The six ideas everything rests on
1. Time value of money. A dollar today is worth more than a dollar later. Discount future cash at a rate that matches its risk.
2. No arbitrage. Two things with the same future cash flows must have the same price today. This prices bonds, forwards and options.
3. Risk and return. Investors want more expected return to carry risk they cannot diversify away.
4. Diversification. Spreading money across assets that do not move together cuts risk for free. Only the market wide part of risk earns a premium.
5. Market efficiency. Prices already hold most public information, so beating the market after costs is hard. Not perfect, some prices are wrong, but the burden of proof is on the claim.
6. Value comes from cash flows, not accounting profit. Use cash that actually moves, at the time it moves.

## Workflow for valuing a deal, project or business
1. Write the cash flows. Year by year, after tax, including the upfront cost, working capital and the end value or sale price.
2. Pick the discount rate. Use the return on an investment of the same risk. For a firm use WACC; for equity use CAPM or a market comparable. For property use market cap rates and the rate on similar deals. See references/formulas.md.
3. Compute NPV. Accept when NPV is above zero. Also report IRR and payback, but NPV wins when they disagree.
4. Run sensitivity. Change price, volume, costs, rate and exit value one at a time; then a downside case. Say which input moves the answer most.
5. Check with a second method. Comparables, multiples or cap rate on the same asset. A large gap means an input is wrong.
6. Write the answer in plain words. Number, range, the two or three inputs that matter, and the risks.

## Capital budgeting rules
1. Use incremental cash flows only, what changes because of the decision.
2. Ignore sunk costs. Include opportunity costs, such as land you already own.
3. Include working capital going in and coming back.
4. Discount at the project's risk, not the company's average, when the project is riskier or safer.
5. IRR traps. Several IRRs when cash flows change sign more than once. IRR ranks projects of different size or length wrongly. Use NPV for the choice.
6. Real options. The right to wait, expand or abandon has value. A project with a small negative NPV can still be worth starting when it opens a valuable option.

## Risk and portfolio rules
1. Total risk is volatility, the standard deviation of returns.
2. Portfolio risk depends on correlation. Low or negative correlation cuts risk.
3. Efficient frontier. For each level of risk there is one best mix. Everyone holds the same risky mix and changes risk by adding cash or borrowing.
4. Beta measures market risk. CAPM says expected return equals the risk free rate plus beta times the market premium.
5. APT and factor models add more risk factors, such as size, value, momentum and rates.
6. Judge a fund or manager by risk adjusted return, Sharpe ratio or alpha against the right benchmark, never by raw return.

## Fixed income
1. A bond price is the present value of its coupons and principal at the market yield.
2. Price and yield move in opposite ways. Longer duration means bigger price moves.
3. Duration is the weighted average time to cash flows and the first order rate sensitivity. Convexity is the curve on top.
4. The yield curve gives a different rate for each maturity. Bootstrap spot rates from bond prices.
5. Credit risk. Expected loss equals probability of default times loss given default times exposure. A credit spread pays for that plus a risk premium.

## Derivatives
1. Forward price equals spot grown at the carry cost, less any income the asset pays.
2. Futures are standardised forwards, marked to market daily.
3. Swaps exchange one stream of payments for another, such as fixed for floating rates.
4. Options. A call is the right to buy, a put the right to sell. Value rises with volatility and time.
5. Put call parity links calls, puts, the stock and a bond. Black Scholes prices European options from five inputs.
6. Hedging uses derivatives to cut a risk you already have. Speculation adds risk. Say which one a strategy is doing.

## Market efficiency and behaviour
1. Weak, semi strong and strong forms. Most evidence supports weak and much of semi strong.
2. Known anomalies, size, value, momentum, are small and shrink after costs.
3. Behavioural biases: overconfidence, loss aversion, anchoring, herding, mental accounting, disposition effect. Use them to explain client behaviour, not to promise returns.
4. Red flags in a pitch: steady high returns with no losing months, no clear source of return, fees hidden, returns quoted without risk, past results presented as a promise.

## Quant tools, when to reach for them
1. Regression to estimate beta or a factor model. Check R squared, residuals and outliers.
2. Time series for returns and rates: autocorrelation, mean reversion, volatility clustering, GARCH.
3. Value at Risk gives a loss level for a confidence and time window. It says nothing about how bad the tail is, so add stress tests.
4. PCA to find the few factors that drive a yield curve or a basket.
5. Monte Carlo when cash flows depend on uncertain paths.

## Real estate mapping, our addition
1. Cap rate equals net operating income divided by price. Lower cap rate means a higher price for the same income.
2. Value a rental as a DCF of NOI plus a sale at the end, discounted at a rate above the cap rate by the expected growth.
3. Leverage raises the return on equity and its risk. Always show the unlevered and levered IRR side by side.
4. Debt service coverage equals NOI divided by loan payments; lenders often want 1.2 or more.
5. For Dubai, Portugal and New Zealand deals, add transfer taxes, agent fees, service charges and currency risk to the cash flows.

References
1. references/formulas.md, every formula with a worked example.
2. references/courses.md, the three MIT courses, lecture order and links, how to study them.
