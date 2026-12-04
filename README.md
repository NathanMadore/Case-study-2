# Case Study 2: A Currency Factor Model

MATH 60231, Financial Econometrics, HEC Montréal, Fall 2026 (individual work)

This repository contains the code and data behind the write-up. It builds a factor model of the monthly returns of five currencies (USD, EUR, JPY, GBP, CHF) measured against the Canadian dollar, for the risk management of a Canadian investment company's foreign holdings. A hand-written principal component analysis (PCA) identifies the common sources of currency risk, which then guide the choice of factors in a regression model. The main finding is a single dominant "CAD factor" (64.4% of the variance) that observable economic variables explain only in part.

## Main assumptions and hypotheses

The analysis rests on a few framing assumptions, chosen at the start, and tests a set of hypotheses drawn from the literature and the brief.

**Framing assumptions**

| Assumption | Why |
| --- | --- |
| **Purpose: risk management and hedging.** The model is built for the risk management team of a Canadian investment company, to measure, decompose and hedge the currency risk of its foreign holdings (US, euro area, Japan, UK, Switzerland). | This mandate sets every other choice: what "good" means (describing risk, not predicting returns), the end user, and the applications discussed in Section 4 of the write-up. |
| **Explanation, not forecasting.** Currency returns are explained with factors observed in the same month. | Exchange rates are notoriously hard to forecast; a random walk is difficult to beat out of sample (Meese & Rogoff, 1983). Same-month factors fit a risk mandate. |
| **CAD as the home (base) currency.** Every exchange rate is the CAD price of one unit of foreign currency, so a positive return means the foreign currency gains against CAD. | The investor is Canadian, so currency risk is measured in CAD. As every rate shares the CAD leg, a common CAD component is expected by construction. |
| **Secondary user: portfolio managers, with conditions.** | The same loadings can translate views on oil or equities into currency exposures, but the model is not tested for predictive power, so it structures views rather than generating trading signals. |
| **Honest evaluation.** All choices are made on 1999–2019; 2020–2025 is held out and used once. | A model meant for an institution should be judged on data it has never seen. |

**Hypotheses tested**

| Hypothesis | Source | Where tested | Outcome |
| --- | --- | --- | --- |
| A single common factor (the base currency against all others) dominates currency returns. | Dollar factor: Lustig, Roussanov & Verdelhan (2011); Verdelhan (2018) | PCA, Tables 2.2 and 2.4 | Supported: PC1 explains 64.4% of the variance, all loadings positive. |
| The second component is a carry factor. | Lustig, Roussanov & Verdelhan (2011) | PCA, Tables 2.2 and 2.3 | Rejected: PC2 is a safe-haven contrast (JPY against the European currencies); the set has no high-yield currency. |
| CAD is a risk-sensitive commodity currency: it falls when equities and oil fall. | Canada's export structure | Tables 2.3 and 3.2 | Supported: PC1 correlates −0.47 with MKT and −0.33 with oil; USD loads −0.165 on MKT and −0.057 on oil. |
| JPY (and other safe havens) gain in risk-off episodes. | Safe-haven literature | Table 3.2 | Supported for JPY (positive VIX loading, 0.033). |
| Bilateral links (interest and inflation differentials) explain each currency beyond the common factor. | The brief's home / foreign / link structure | Table 3.1, Panel B | Supported only for GBP. |
| Uncovered interest parity holds (coefficient −1/12 on the lagged differential). | Textbook link between rates and exchange rates; Fama (1984) | Table 3.1, Panel B | Rejected only for GBP; opposite sign for EUR, JPY, CHF (forward premium puzzle). |
| Non-energy commodities add information beyond oil. | Canada's exports beyond oil | Table 3.1, Panel B | Not supported: COM is not significant at 5% for any currency. |
| Foreign currency exposure is a natural hedge for foreign equities, which argues for partial hedging. | Campbell, Serfaty-de Medeiros & Viceira (2010) | Tables 2.3 and 3.2 | Supported: foreign currencies gain against CAD when equities fall, most clearly for JPY. |

## Where to start

| What | Where |
| --- | --- |
| The write-up | `Case study - Write-up.docx` |
| The analysis: every table and figure in the write-up | `case_study_2.ipynb` |
| The tables and figures as images (also in the write-up's appendix) | `output/tables/`, `output/figures/` |

The notebook follows the brief: Sections 1 to 3 answer questions 1 to 3, and question 4 (application) is conceptual and discussed in the write-up only. Each table and figure in the notebook is followed by a **Result** cell that states the finding and names the section of the write-up that uses it. The last cell, "Numbers cited in the text", prints the few numbers quoted in the write-up that are not read directly from a table.

## Map of the brief

| Brief | Notebook | Write-up | Tables / figures |
| --- | --- | --- | --- |
| Q1 (a)–(d): data, returns, descriptive statistics | Section 1 | Section 1 | Tables 1.1–1.2, Figures 1.1–1.3 |
| Q2 (a)–(g): PCA (own function; only `np.linalg.eigh` is built-in, see 2 (a)) | Section 2 | Section 2 | Tables 2.1–2.4, Figures 2.1–2.3 |
| Q3 (a)–(e): factor model | Section 3 | Section 3 | Tables 3.1–3.3 |
| Q4 (a)–(c): application | – | Section 4 and Conclusion | Uses Tables 2.2, 2.3, 3.2, 3.3 and Figure 2.3 |

## Repository layout

```text
Case-study-2/
├── README.md
├── requirements.txt              Python packages (pinned versions)
├── Case study - Write-up.docx    the write-up
├── case_study_2.ipynb            the analysis
├── download_data.py              downloads the public data (FRED, Ken French, Bank of Canada) into data/
├── data/                         raw data: exchange rates (WRDS) and factor data
└── output/                       saved by the notebook (PNG)
    ├── tables/                   Tables 1.1–3.3
    └── figures/                  Figures 1.1–2.3
```

## How to run

Requires Python 3.11 or later.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (macOS / Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Open `case_study_2.ipynb` in VS Code (Jupyter extension) or Jupyter, select the `.venv` kernel and run **Restart & Run All**. `requirements.txt` installs `ipykernel` only; for the browser interface, also run `pip install notebook`.

- The notebook must be run from the repository root, because the data paths are relative (`data/`).
- Every table and figure is written as a PNG named after its number, tables to `output/tables/` and figures to `output/figures/` (for example `output/tables/Table_2.1_...png`).
- The parallel analysis uses a fixed seed (60231), so every run reproduces the same tables.

## Data

The data files are included, so the notebook runs as is. They are saved raw, and every transformation (month-end values, cross rates, returns, factors) is done in the notebook. The `data/` folder is the only link between the download script and the notebook (the notebook does not import the script):

```text
download_data.py ──writes──► data/fred_monthly.csv ─┐
                             data/fred_daily.csv    │
                             data/ff_factors.csv    ├──read by──► case_study_2.ipynb
                             data/boc_bcpi.csv      │             (DATA_DIR = Path("data"))
WRDS website (manual) ─────► data/fx_daily.csv ─────┘
```

| File | Source | Content |
| --- | --- | --- |
| `fx_daily.csv` | WRDS, Federal Reserve Bank Reports → Foreign Exchange Rates (H.10), daily, 1998-12-01 to 2025-02-07 (last date available on WRDS) | `dexcaus` (CAD per USD), `dexjpus` (JPY per USD), `dexszus` (CHF per USD), `dexuseu` (USD per EUR, from 1999-01-04), `dexusuk` (USD per GBP) |
| `fred_monthly.csv` | FRED (OECD MEI, BLS, Eurostat) | Overnight rates (`IRSTCI01xxM156N`) and 3-month rates (`IR3TIB01xxM156N`) for CA, US, EZ, JP, GB, CH; CPI for the same six (`xxxCPIALLMINMEI`, `CPIAUCNS`, `CP0000EZ19M086NEST`) |
| `fred_daily.csv` | FRED | WTI crude oil (`DCOILWTICO`), VIX (`VIXCLS`) |
| `ff_factors.csv` | Ken French Data Library | Fama–French 3 factors and the risk-free rate, monthly, % per month |
| `boc_bcpi.csv` | Bank of Canada (Valet API) | Commodity price index (BCPI) in USD, monthly average of daily prices: total (`M.BCPI`), excluding energy (`M.BCNE`), energy (`M.ENER`) |

To re-download the data (not needed to run the notebook):

- **Exchange rates (WRDS website):** Federal Reserve Bank Reports → Foreign Exchange Rates → Data, daily, 1998-12-01 to the latest date; series EXCAUS, EXJPUS, EXSZUS, EXUSEU, EXUSUK; output as CSV, saved as `data/fx_daily.csv`.
- **Public data:** `python download_data.py` (needs only pandas and the standard library).

Known gaps:

- **Rates:** the 3-month rate starts in 2002-04 for JP and 1999-07 for CH, which is why the overnight rates (complete for all six from 1999) are used.
- **CPI:** the OECD CPI series stop early (JP in 2021-06, CA and GB in 2025-03, CH in 2025-04). The estimation period is complete; in the test period, models with the Japanese inflation factor use 18 months.

## Design choices

The mandate and the CAD base are set out above, under "Main assumptions and hypotheses".

### Data and sample

| Choice | Decision | Reason |
| --- | --- | --- |
| Home currency | CAD | The investor is Canadian, so every return is measured in CAD. |
| Currencies | USD, EUR, JPY, GBP, CHF | The main foreign markets of a Canadian investor, mixing safe-haven and risk-sensitive currencies, all with long public macroeconomic data. |
| Exchange rates | Federal Reserve H.10 rates (WRDS), CAD cross rates built from the USD quotes | H.10 quotes every rate against USD; triangular arbitrage keeps cross rates close to direct quotes. |
| Quote and return | CAD per unit of foreign currency, log returns of month-end rates | A positive return means the foreign currency gains against CAD. Log returns make cross rates exact and add up over time; month-end rates avoid the smoothing and artificial autocorrelation of monthly averages. |
| Spot vs excess returns | Spot returns | The spot rate is what moves the value of the foreign holdings; the interest differential is instead used as a factor, which allows a test of uncovered interest parity (UIP). |
| Frequency | Monthly | Matches the macroeconomic factors; quarterly data would leave about 100 observations, too few for up to eight regressors. |
| Sample | Feb 1999 – Jan 2025, 312 monthly returns | Starts with the first monthly euro return; ends with the last full month on WRDS. |
| Estimation / test split | Estimation Feb 1999 – Dec 2019 (251 months); test Jan 2020 – Jan 2025 (61 months) | Every modelling choice is made on the estimation period. The test period is used once, to compute an out-of-sample R² in a regime the model has never seen (COVID, the 2022 rate shock). The preferred model is then re-estimated on the full sample to check the stability of its loadings. |

### Candidate factors

Organized as in the brief: the home country, the foreign country and the link between them, plus global risk.

| Role | Factor | Source | Transformation |
| --- | --- | --- | --- |
| Global risk | MKT: US equity market excess return | Ken French (Mkt-RF) | Already a return; % → decimal |
| Global risk | VIX | FRED (`VIXCLS`) | Log change of the month-end level |
| Home (Canada) | OIL: WTI crude oil | FRED (`DCOILWTICO`) | Log change of the month-end price |
| Home (Canada) | COM: commodities excluding energy, added in step 3 (b) | Bank of Canada (`M.BCNE`) | Log change of the monthly index (excluding energy so that it does not repeat oil) |
| Link | DID: change in the overnight interest differential, foreign − Canada | FRED (OECD MEI) | Same-month change, per year |
| Link | INF: inflation differential, foreign − Canada | FRED (OECD, BLS, Eurostat) | Monthly log change in CPI, foreign − Canada |
| Link | ID: lagged level of the interest differential (the carry) | FRED (OECD MEI) | Level at the end of the previous month, per year; used only to test UIP |
| Common FX | DOL: dollar-type factor | Built from the currency returns | Average return of the other four currencies (leave-one-out), so that no currency is regressed on itself |

The Fama–French size and value factors (SMB, HML) were not used, as they have no economic link to currencies.

### PCA

| Choice | Decision | Reason |
| --- | --- | --- |
| Matrix | Covariance of the demeaned returns, not standardized | All five series are returns in the same unit, so differences in volatility are part of the risk. A correlation-based PCA keeps the same number of components (last cell of the notebook). |
| Method | Hand-written: covariance matrix, `np.linalg.eigh` (the only built-in step), sorting, sign set so each eigenvector's loadings sum to a positive number | Required by the brief. Algebra checks confirm the function (eigenvalues sum to the total variance, VΛV′ = Σ, uncorrelated components). |
| Number of components | Scree plot, Kaiser, Jolliffe, cumulative 80%, broken stick and parallel analysis, reported side by side (Table 2.2, Figure 2.2) | No single rule is definitive; their disagreement is part of the discussion. |
| Stability | Rolling 60-month windows inside the estimation period (Figure 2.3) | Checks whether the components keep their shape without using the test period. |

### Factor model

| Choice | Decision | Reason |
| --- | --- | --- |
| Specifications | M1 (DOL), M2 (MKT, VIX, OIL, COM), M3 (M2 + DID, INF), M4 (M3 + DOL), and M3 + ID to test UIP | Nested models show what each group of factors adds (Table 3.1). |
| Estimation | OLS per currency, Newey-West standard errors with 4 lags | Residuals are fat-tailed and may be autocorrelated; 4 lags is close to the rule 0.75·T^(1/3) ≈ 4.7 for T = 251. |
| Preferred model | M4 | The only specification with a positive out-of-sample R² for all five currencies (Table 3.3). M3 is fully economic and easier to read, but for risk measurement fit was judged more important. |
| Quality | Adjusted R², out-of-sample R² against the estimation-period mean (Campbell & Thompson, 2008), full-sample re-fit, residual diagnostics and VIFs | Covers in-sample fit, fit on unseen data, stability and specification. |

## Key results

1. **One dominant component.** PC1 explains 64.4% of the variance, with all five loadings positive, and is almost perfectly correlated with DOL (1.00, Table 2.3): the Canadian dollar moving against all five currencies at once. PC2 (17.8%) opposes JPY to the European currencies, a safe-haven contrast that is unstable after 2016 (Figure 2.3).
2. **Economic factors explain only part of it.** The strongest correlation of PC1 with an observable factor is −0.47 with the equity market (Table 2.3). The global factors alone reach an adjusted R² of 37.9% for USD and 28.6% for JPY but stay below 11% for EUR, GBP and CHF (exchange-rate disconnect).
3. **Preferred model M4.** Adjusted R² of 41.4% to 57.9% (Table 3.1) and out-of-sample R² of 25.2% (USD) to 55.5% (CHF) (Table 3.3).
4. **Loadings.** DOL loads 0.504 (USD) to 1.136 (CHF). USD loads negatively on the equity market (−0.165) and oil (−0.057), JPY positively on the VIX (0.033), and GBP on its interest differential (1.551) (Table 3.2). UIP is rejected only for GBP.
5. **Instability.** USD decoupled from the other currencies after 2020 (DOL alone gives an out-of-sample R² of 0.8% for USD), and PC1's share ranges from 49% to 82% across rolling windows.

Dated episodes used in the write-up (monthly log returns, printed by the last notebook cell; + = the foreign currency gains against CAD):

| Month | Event | Returns |
| --- | --- | --- |
| Oct 2008 | Global financial crisis (failure of Lehman Brothers) | Average of the five +10.4%; JPY +21.3%, USD +13.7%, CHF +9.5% |
| Jan 2015 | Oil price collapse; the Swiss National Bank removes the EUR/CHF floor | Average +9.0%; CHF +16.7%, JPY +11.2%, USD +9.2% |
| Jun 2016 | Brexit referendum | GBP −9.95%; JPY +6.8% |

## Limitations of the data

- **Timing:** exchange rates, oil and the VIX are month-end values, but the OECD interest rates and the commodity index are monthly averages, so a move late in the month appears partly in the next month (this also creates autocorrelation, Table 1.2).
- **CPI:** not seasonally adjusted (the differential removes only the seasonality common to both countries) and published with a lag, so the month's inflation is not known at month-end.

## References

The write-up's bibliography (APA), including the data sources.

**Data**

- Bank of Canada. (2026). *Bank of Canada commodity price index (BCPI), monthly: total, excluding energy, energy* [Data set; series M.BCPI, M.BCNE, M.ENER]. Valet API. https://www.bankofcanada.ca/rates/price-indexes/bcpi/
- Board of Governors of the Federal Reserve System. (2025). *Foreign exchange rates (H.10), daily* [Data set]. Retrieved from Wharton Research Data Services (WRDS).
- Federal Reserve Bank of St. Louis. (2026). *FRED, Federal Reserve Economic Data* [Data set; OECD Main Economic Indicators interest rates and CPI, BLS CPI-U, Eurostat HICP, WTI crude oil (DCOILWTICO), CBOE VIX (VIXCLS)]. https://fred.stlouisfed.org
- French, K. R. (2026). *Fama/French 3 factors, monthly* [Data set]. Kenneth R. French Data Library. https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html

**Course material**

- Sanford, A. (2026). *MATH 60231 Case study II: A currency factor model* [Assignment]. HEC Montréal.

**Methods (PCA and regression)**

- Campbell, J. Y., & Thompson, S. B. (2008). Predicting excess stock returns out of sample: Can anything beat the historical average? *Review of Financial Studies*, 21(4), 1509–1531.
- Cattell, R. B. (1966). The scree test for the number of factors. *Multivariate Behavioral Research*, 1(2), 245–276.
- Horn, J. L. (1965). A rationale and test for the number of factors in factor analysis. *Psychometrika*, 30(2), 179–185.
- Jackson, D. A. (1993). Stopping rules in principal components analysis: A comparison of heuristical and statistical approaches. *Ecology*, 74(8), 2204–2214.
- Jolliffe, I. T. (2002). *Principal component analysis* (2nd ed.). Springer.
- Kaiser, H. F. (1960). The application of electronic computers to factor analysis. *Educational and Psychological Measurement*, 20(1), 141–151.
- Newey, W. K., & West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica*, 55(3), 703–708.

**Exchange rates and factor models**

- Campbell, J. Y., Serfaty-de Medeiros, K., & Viceira, L. M. (2010). Global currency hedging. *Journal of Finance*, 65(1), 87–121.
- Engel, C., Mark, N. C., & West, K. D. (2015). Factor model forecasts of exchange rates. *Econometric Reviews*, 34(1–2), 32–55. https://doi.org/10.1080/07474938.2014.944467
- Fama, E. F. (1984). Forward and spot exchange rates. *Journal of Monetary Economics*, 14(3), 319–338. https://doi.org/10.1016/0304-3932(84)90046-1
- Fama, E. F., & French, K. R. (1993). Common risk factors in the returns on stocks and bonds. *Journal of Financial Economics*, 33(1), 3–56.
- Greenaway-McGrevy, R., Mark, N. C., Sul, D., & Wu, J.-L. (2018). Identifying exchange rate common factors. *International Economic Review*, 59(4), 2193–2218.
- Lustig, H., Roussanov, N., & Verdelhan, A. (2011). Common risk factors in currency markets. *Review of Financial Studies*, 24(11), 3731–3777.
- Meese, R. A., & Rogoff, K. (1983). Empirical exchange rate models of the seventies: Do they fit out of sample? *Journal of International Economics*, 14(1–2), 3–24.
- Obstfeld, M., & Rogoff, K. (2000). The six major puzzles in international macroeconomics: Is there a common cause? *NBER Macroeconomics Annual*, 15, 339–390.
- Verdelhan, A. (2018). The share of systematic variation in bilateral exchange rates. *Journal of Finance*, 73(1), 375–418.

**Events**

- Bank of Japan. (2022, December 20). *Statement on monetary policy*. https://www.boj.or.jp/en/mopo/mpmdeci/state_2022/k221220a.htm
- Electoral Commission. (2016). *Results and turnout at the EU referendum*. https://www.electoralcommission.org.uk/research-reports-and-data/our-reports-and-data-past-elections-and-referendums/results-and-turnout-eu-referendum
- Financial Crisis Inquiry Commission. (2010). *Lehman Brothers chronology and documents*. FRASER, Federal Reserve Bank of St. Louis. https://fraser.stlouisfed.org/files/docs/historical/fct/fcic/fcic_docs_lehman_20100901.pdf
- HM Treasury. (2022, September 23). *The Growth Plan 2022*. GOV.UK. https://www.gov.uk/government/publications/the-growth-plan-2022-documents/the-growth-plan-2022-html
- Swiss National Bank. (2015, January 15). *Swiss National Bank discontinues minimum exchange rate and lowers interest rate to −0.75%* [Press release]. https://www.snb.ch/en/publications/communication/press-releases/2015/pre_20150115
