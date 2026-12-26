# Euro Fragmentation Monitor

Monitoring euro area sovereign spreads: whether fundamentals justify them, and what they imply for each country's debt sustainability.

![10-year spreads vs Germany](charts/spreads.png)

## Why this matters

When a euro area country's borrowing costs rise relative to Germany's, there are two very different possible explanations. 
Either investors are pricing genuine risk in the country's public finances, or the spread reflects fragmentation, meaning it has moved beyond what the country's fundamentals can justify.

The distinction matters for investors, but also for the European Central Bank (ECB). In 2022, the ECB introduced the Transmission Protection Instrument (TPI), which allows it to buy a country's government bonds to bring its borrowing costs down. 
However, it may only do so when the rise in spreads is not
justified by that country's fundamentals.

This project builds a public, regularly updated monitor that aims to make this distinction measurable.

## Key findings (November 2026)

For most of the euro's history, France borrowed at rates close to Germany's, but this has changed over the past year. 
In November 2026, France's 10-year spread over Germany reached 151.7 bp, more than double its February level (65.6 bp) and, notably, above Italy's (120.4 bp). 
Meanwhile, the former crisis countries Spain (59.5 bp), Portugal (44.6 bp) and Greece (89.7 bp) now borrow more cheaply than both.

According to the model, France's fiscal position explains only part of this repricing. About 70-90 bp of its spread cannot be explained which is the largest gap since 2014. Belgium shows a simmilar, although smaller, gap of about 50 bp. Italy shows the opposite: it is priced more favourably than its fundamentals would suggest, even though its debt arithmetic leaves it with the least room of any country before reaching its fiscal breaking point. 

## Data

- **10-year government bond yields:** ECB long-term interest rate statistics, monthly.
- **Countries:** - **Countries:** Italy, France, Spain, Portugal, Greece, Belgium, Austria, Netherlands and Finland, with Germany as the benchmark. Ireland is excluded because multinational activity distorts its GDP figures.
- **Sample:** January 2001 onwards (Greece joined the euro in 2001; earlier spreads include currency risk).
- **Known gap:** Greece has no value for July 2015 (bank closure and capital controls).
- **Benchmark:** Germany, because it has the largest and safest bond market in the euro area. Note that a spread can also widen when German yields fall, for example when investors rush into German bonds during a crisis, even if the other country's yield is unchanged.
- **Debt and budget balance:** Eurostat government finance statistics, annual, lagged by one year to avoid look-ahead bias.
- **GDP growth:** Eurostat national accounts, real GDP growth, lagged by one year.
- **Market stress:** ECB Composite Indicator of Systemic stress (CISS), monthly average of daily values.
- **ECB policy rate:** ECB deposit facility rate, monthly.

*Source: ECB statistics, Eurostat.*

## Model (work in progress)

A panel regression explains each country's spread with its budget balance, debt, GDP growth (all lagged by one year), euro area financial stress (ECB CISS) and the ECB deposit rate. It includes country fixed effects, so each country is compared with its own normal relationship to fundamentals and uses standard errors clustered by country and year. It is estimated from 2014 onwards for eight countries. Greece is excluded from the estimation because much of its debt is held by official creditors on concessional terms.

![Spread not explained by fundamentals](charts/unexplained.png)

The chart shows how far each countrie's spread has moved from the level  its fundamentals would predict. Valueas above zero mean a country pays more than it's fiscal position justifies. Values below zero mean it pays less. 

Although the model contains no political information, it flags Italy's 2018-2019 budget dispute with the European Commision, when the unexplained spread reached around 150 bp. This suggests the model captures genuine episodes of market stress rather than noise.

France and Belgium stayed within roughly ± 30 bp of fair value for almost twelve years. In autumn 2026, their gaps widened to about 86 bp and 53 bp respectively. These are the largest gaps in their own history since 2014. France's gap is about half the size of Italy's 2018 peak, but it opened much faster.

The model shows that France's spread widened far beyond what fundamentals explain. 

Market commentary attributes this to political uncertainty, the absence of a credible consolidation plan ([Bank of Singapore](https://www.bankofsingapore.com/research/oats-on-the-edge.html)), and the ECB's signal that the TPI will not be used ([Continuum Economics](https://continuumeconomics.com/a/0db0c659/ecb-wont-come-to-frances-rescue)).

## Breaking point

The second part of the monitor asks how much room each country has before its debt becomes hard to stabilise. To asnwer this, I use the debt-stabilising primary balance, b = (r − g) × d, which tells us the primary surplus a country needs to keep its debt ration constatnt. Here, r is today's 10-year yield, g is nominal growth (median real growth over the last ten years plus 2% inflation) and d is the debt ratio. 

Since large primary surpluses are rare and hard to sustain for long periods,I use 3% of GDP as a realistic ceiling ([Eichengreen and Panizza, 2016](https://www.nber.org/papers/w20316)). The breaking-point spread is the spread at which a country would need exactly this surplus and the room left is how far today's spread is from that point.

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

## Limitations

- Fundamentals are annual, so the model has limited information to separate their effects. With corrected standard errors, only debt is clearly statistically significant.
- The growth coefficient is likely distorted by the COVID shock and the ECB's response in 2020–2022.
- The model includes no measure of political risk, so "unexplained" does not necessarily mean "unjustified".
- The breaking-point calculation applies today's market yield to all debt, so it is a long-run view. For Greece, much of the debt is held by official creditors at low rates.

## Roadmap

- [x] **Phase 1 - Spreads:** 10-year yields and spreads vs Germany for 5 countries
- [x] **Phase 2 - Fundamentals:** debt, deficit, growth and market stress data
- [x] **Phase 3 - Fragmentation model:** fair-value spread and unexplained spread per country
- [x] **Phase 4 - Breaking point:** what market rates imply for each country's required primary surplus
- [ ] **Phase 5 - Release:** website, research note and public dataset

## How to run

Install the required libraries, then run the scripts in this order:

    pip install -r requirements.txt
    python get_spreads.py
    python get_fundamentals.py
    python build_dataset.py
    python model.py
    python breaking_point.py
    python make_charts.py

## Repository structure

- `get_spreads.py`: downloads 10-year yields from the ECB and calculates spreads
- `get_fundamentals.py`: downloads debt, budget balance and GDP growth from Eurostat
- `build_dataset.py`: combines everything into one monthly panel, with the CISS and ECB rate
- `model.py`: estimates the fair-value models and the unexplained spread
- `breaking_point.py`: calculates the debt-stabilising surplus and breaking-point spreads
- `make_charts.py`: creates the charts
- `data/`: all datasets produced by the scripts
- `charts/`: all charts

## About

Built by Ashley Eads, BSc Business Administration student at Frankfurt School of Finance & Management.
