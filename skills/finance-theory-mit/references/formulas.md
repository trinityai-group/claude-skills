# Formulas with worked examples

Notation. r is the rate per period, n the number of periods, C a cash flow, g a growth rate.

## Time value
- Future value: FV = PV (1 + r)^n
- Present value: PV = C / (1 + r)^n
- NPV = sum of C_t / (1 + r)^t, t from 0 to n, with C_0 usually negative.
- Perpetuity: PV = C / r
- Growing perpetuity: PV = C1 / (r - g), needs r > g
- Annuity: PV = C (1 - (1 + r)^-n) / r
- Loan payment: C = PV r / (1 - (1 + r)^-n)
- Effective annual rate: EAR = (1 + APR/m)^m - 1
- Real rate: (1 + nominal) / (1 + inflation) - 1

Example. Pay 100,000 today, get 30,000 a year for 5 years, r = 10%.
Annuity factor = (1 - 1.1^-5) / 0.1 = 3.7908. PV = 113,724. NPV = 13,724, accept.

## Bonds
- Price = sum of coupon / (1 + y)^t + face / (1 + y)^n
- Macaulay duration D = sum of t PV(C_t) / Price
- Modified duration = D / (1 + y). Price change about -ModD x change in yield.
- Convexity adds + 0.5 x Convexity x (change in y)^2
- Forward rate from spots: (1 + s2)^2 = (1 + s1)(1 + f12)

Example. 5 year bond, 5% coupon, yield 6%: price 95.79. Modified duration about 4.3, so a 1 point yield rise cuts price about 4.3%.

## Stocks
- Dividend discount, Gordon: P0 = D1 / (r - g)
- Price to earnings link: P/E = payout x (1 + g) / (r - g)
- Growth from reinvestment: g = retention ratio x ROE
- Present value of growth opportunities: P0 = E1 / r + PVGO

## Firm value and discount rates
- Free cash flow = EBIT (1 - tax) + depreciation - capex - change in working capital
- WACC = E/V x rE + D/V x rD x (1 - tax)
- Unlever beta: bA = bE x E/V + bD x D/V
- Terminal value = FCF_(n+1) / (WACC - g), keep g at or below long run economy growth.

## Risk and return
- Expected return E(R) = sum of p_i R_i
- Variance of a two asset mix: w1^2 s1^2 + w2^2 s2^2 + 2 w1 w2 rho s1 s2
- Beta = Cov(Ri, Rm) / Var(Rm)
- CAPM: E(Ri) = rf + beta (E(Rm) - rf)
- Sharpe ratio = (E(R) - rf) / s
- Alpha = actual return - CAPM return
- APT: E(Ri) = rf + sum of beta_ik x factor premium_k

Example. rf 4%, market premium 6%, beta 1.3: cost of equity 11.8%.

## Derivatives
- Forward: F = S (1 + r)^T, less PV of income; continuous: F = S e^((r - q)T)
- Put call parity: C - P = S - K e^(-rT)
- Black Scholes call: C = S N(d1) - K e^(-rT) N(d2)
  d1 = (ln(S/K) + (r + s^2/2) T) / (s sqrt T), d2 = d1 - s sqrt T
- Binomial step: risk neutral p = ((1 + r) - d) / (u - d)
- Option value rises with volatility and time for both calls and puts, except early exercise cases.

## Credit
- Expected loss = PD x LGD x EAD
- Spread is about PD x LGD for a one year bond, plus a risk premium.

## Risk measures
- Parametric VaR = z x s x position x sqrt(days), z 1.65 for 95%, 2.33 for 99%.
- Expected shortfall is the average loss beyond the VaR level; prefer it for fat tails.

## Real estate, our addition
- Cap rate = NOI / price
- Gross yield = annual rent / price
- Cash on cash = yearly pre tax cash flow / equity put in
- DSCR = NOI / annual debt service
- Loan to value = loan / property value

Example. NOI 60,000, price 1,000,000: cap rate 6%. Loan 650,000 at 7% over 25 years, payment about 55,800 a year. DSCR 1.08, below a typical 1.2 bar, so the deal needs more equity or a better price.

## Common mistakes
1. Discounting nominal cash flows at a real rate or the reverse.
2. Using the company WACC for a project with different risk.
3. Terminal growth above the discount rate, or above long run GDP.
4. Counting interest in cash flows and also in WACC.
5. Using IRR to choose between projects of different size.
6. Ignoring taxes, fees, working capital or currency.
7. Treating past returns or a backtest as a forecast.
