# Euro Fragmentation Monitor

Monitoring euro area sovereign spreads: whether fundamentals justify them, and what they imply for each country's debt sustainability.

![10-year spreads vs Germany](charts/spreads.png)

## Why this matters

When a euro area country's borrowing costs rise relative to Germany's, there are two very different possible explanations. 
Either investors are pricing genuine risk in the country's public finances, 
or the spread reflects fragmentation, meaning it has moved beyond what the country's fundamentals can justify.

The distinction matters for investors, but also for the European Central Bank (ECB). 
In 2022, the ECB introduced the Transmission Protection Instrument (TPI), which allows it to buy a country's government bonds to bring its borrowing costs down. 
However, it may only do so when the rise in spreads is not
justified by that country's fundamentals.

This project builds a public, regularly updated monitor that aims to make this distinction measurable.

## First finding

For most of the euro's history, France borrowed at rates close to Germany's. That has changed.
In November 2026, France's 10-year spread over Germany reached 151.7 bp, more than double its February level (65.6 bp) and, notably, above Italy's (120.4 bp). 
Meanwhile, the former crisis countries Spain (59.5 bp), Portugal (44.6 bp) and Greece (89.7 bp) now borrow more cheaply than both.

Whether France's repricing is justified by its fiscal position is the question Phase 3 will address.

## Data

- **10-year government bond yields:** ECB long-term interest rate statistics, monthly
- **Countries:** - **Countries:** Italy, France, Spain, Portugal, Greece, Belgium, Austria, Netherlands and Finland, with Germany as the benchmark. Ireland is excluded because multinational activity distorts its GDP figures.
- **Sample:** January 2001 onwards (Greece joined the euro in 2001; earlier spreads include currency risk)
- **Known gap:** Greece has no value for July 2015 (bank closure and capital controls)
- **Benchmark:** Germany, because it has the largest and safest bond market in the euro area. Note that a spread can also widen when German yields fall, for example when investors rush into German bonds during a crisis, even if the other country's yield is unchanged.
- **Debt and budget balance:** Eurostat government finance statistics, annual, lagged by one year to avoid look-ahead bias
- **Market stress:** ECB Composite Indicator of Systemic stress (CISS), monthly average of daily values

*Source: ECB statistics.*

## Model (work in progress)

A panel regression explains each country's spread with its budget balance, debt, GDP growth (all lagged by one year) and euro area financial stress (ECB CISS), with country fixed effects, estimated from 2014 onwards. Greece is excluded from the estimation because much of its debt is held by official creditors on concessional terms.

Preliminary result (November 2026): France's spread is about 70–90 bp above what its fundamentals explain, a result that holds across several model versions. Belgium also shows a sizeable positive gap (about 50 bp). These estimates are preliminary; known limitations include annual fundamentals, a short sample and no measure of political risk.
![Spread not explained by fundamentals](charts/unexplained.png)
The chart shows how far each countrie's spread has moved from the level  its fundamentals would predict. Valueas above zero mean a country pays more than it's fiscal position justifies. Values below zero mean it pays less. 
Although the model contains no political information, it flags Italy's 2018-2019 budget dispute with the European Commision as a period of large unexplained spreads, reaching around 150 bp. This suggests the model captures genuine episodes of market stress rather than noise.
France and Belgium stayed within roughly ± 30 bp of fair value for almost twelve years. In autumn 2026, their gaps widened to about 86bp and 53 bp respectively, the largest in their own history since 2014. France's gap is about half the size of Italy's 2018 peak, but it opened much faster.
The model shows that France's spread widened far beyond what fundamentals explain. Market commentary attributes this to political uncertainty, the absence of a credible consolidation plan ([Bank of Singapore](https://www.bankofsingapore.com/research/oats-on-the-edge.html)), and the ECB's signal that the TPI will not be used ([Continuum Economics](https://continuumeconomics.com/a/0db0c659/ecb-wont-come-to-frances-rescue)).

## Breaking point

How much room does each country have before its debt becomes hard to stabilise? Using the debt-stabilising primary balance, b = (r − g) × d, where r is today's 10-year yield, g is nominal growth (median real growth over the last ten years plus 2% inflation) and d is the debt ratio, I calculate the primary surplus each country would need at current market rates.

As a realistic ceiling, I use a primary surplus of 3% of GDP, since large and persistent surpluses are historically rare ([Eichengreen and Panizza, 2016](https://www.nber.org/papers/w20316)). The breaking-point spread is the spread at which the required surplus would reach that ceiling.

| Country | Surplus needed (% of GDP) | Breaking-point spread (bp) | Room left (bp) |
|---|---|---|---|
| Italy | 1.98 | 195 | 75 |
| France | 1.40 | 290 | 138 |
| Greece | 0.13 | 287 | 197 |
| Belgium | 0.85 | 303 | 199 |
| Spain | −0.87 | 444 | 385 |
| Portugal | −0.95 | 487 | 442 |

*November 2026. A negative value means growth exceeds the interest rate, so the debt ratio falls even with a small primary deficit.*

The two parts of the monitor point in different directions. Markets currently price France more harshly than its fundamentals justify, while Italy trades better than its fundamentals suggest, yet on debt arithmetic Italy has the least room of any country. Either markets credit Italy's recent fiscal and political stability, or they underprice its risk.

**Limitations:** today's market yield applies only to new borrowing, so this is a long-run view. For Greece, much of the debt is held by official creditors at low rates, so the market yield overstates its true costs.

## Roadmap

- [x] **Phase 1 - Spreads:** 10-year yields and spreads vs Germany for 5 countries
- [x] **Phase 2 - Fundamentals:** debt, deficit, growth and market stress data
- [x] **Phase 3 - Fragmentation model:** fair-value spread and unexplained spread per country
- [x] **Phase 4 - Breaking point:** what market rates imply for each country's required primary surplus
- [ ] **Phase 5 - Release:** website, research note and public dataset

## How to run

Requires Python with pandas and matplotlib. Then run:

    python get_spreads.py

## About

Built by Ashley Eads, BSc Business Administration student at Frankfurt School of Finance & Management.
