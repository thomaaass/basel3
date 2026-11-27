# Data log

All series are pulled by `productivity.Rmd` when the page is knitted. Last pull: 2026-11-26.
`data/concentration.csv` has one row per country and measure, with source, years and URL.

## Concentration measures

Affected share = bank share of credit × five-bank share, per country, mean of 2005 to 2007.

| Measure in CSV | Definition | Source | Years |
|---|---|---|---|
| `bank_credit_share` | Credit to the private non-financial sector from banks, as a percentage of credit to the private non-financial sector from all lenders. The share is taken each quarter and averaged over the 12 quarters | BIS total credit statistics, dataflow `WS_TC` (version 2.0). Banks: `Q.<country>.P.B.M.XDC.A`. All lenders: `Q.<country>.P.A.M.XDC.A`. Raw download in `data/bis_total_credit.csv` | 2005 Q1–2007 Q4 |
| `cr5_primary` | Share of total banking-system assets held by the five largest credit institutions, mean of the years shown | ECB Banking structural statistical indicators (dataflow `SSI`, series `SSI.A.<country>.122C.S10.X.A1.Z0Z.Z`) for the 12 EU members of 2007, including the UK. BIS CGFS Papers No 60 dataset, Annex Table 1.9, for the United States, Switzerland and Australia | 2005–2007 |
| `affected_share` | `bank_credit_share` × `cr5_primary` / 100 | As above | 2005–2007 |
| `cr5_ecb_2007` | Five-bank share, ECB, single year | ECB `SSI` | 2007 |
| `cr5_cgfs`, `cr5_cgfs_2007` | Five-bank share from the BIS dataset for the eight countries also in the ECB data. Used only to compare the two sources | BIS CGFS Papers No 60 dataset, Annex Table 1.9 | 2005–2007; 2007 |

## Checks and substitutions

- **BIS total credit series codes verified at pull time (2026-11-26).** Key dimensions are frequency, borrowing country, borrowing sector, lending sector, valuation, unit type, adjustment. `P` = private non-financial sector; lending sector `A` = all sectors, `B` = banks, total; `M` = market value; `XDC` = domestic currency (billions); `A` = adjusted for breaks. The series titles returned by the API read "Credit to Private non-financial sector from All sectors at Market value - domestic currency - Adjusted for breaks" and "... from Banks, total at Market value ...". The knit stops if the titles, valuation or units differ. All 15 countries have 12 quarters for both series.
- **ECB series codes verified at pull time.** The ECB five-bank share for Germany in 2007 is 22.004, matching the published 22.0.
- **ECB values against the January 2010 report (2007).** Germany, Italy, Spain, France, Sweden, Belgium and the Netherlands match to one decimal. Two have since been revised in the ECB database: the United Kingdom is 41.3 (report: 40.7) and Finland is 86.1 (report: 81.2). The database values are used.
- **BIS CGFS dataset location.** The URL in the brief (`/publ/cgfs60/cgfs60-datasets.xlsx`) returns 404; the file is now at `https://www.bis.org/publications/cgfs-paper/cgfs60-datasets.xlsx`. The metadata file cited in its table notes also returns 404, so the consolidation basis of the BIS figures could not be checked.
- **BIS CGFS, France.** The series starts in 2007, so the 2005–2007 figure is 2007 only.
- **Countries.** The 15 countries in the growth table. None is missing either component. Ireland, Norway, New Zealand, Canada, Japan and Korea are not in the growth table and are not included.
- **ECB against BIS five-bank share, eight overlap countries.** On the 2005–2007 mean the BIS figure is more than 10 points above the ECB figure for France (+23.7), Sweden (+20.3) and the United Kingdom (+11.3). In 2007 alone it is two countries (France +23.9, Sweden +18.0; United Kingdom +8.4). Spain is +9.1 and Germany +7.3 on the mean. The Netherlands is 1.2 points lower; Belgium and Italy are the same.

## Credit and Basel III

Real credit growth before the crisis and after Basel III, for 19 countries. Results by country are in `data/credit_growth.csv`.

| Item | Definition | Source |
|---|---|---|
| Credit from banks | Credit to the private non-financial sector from banks, market value, domestic currency, adjusted for breaks, quarterly, 1995 Q1–2019 Q4 | BIS total credit statistics, dataflow `WS_TC` (2.0), `Q.<country>.P.B.M.XDC.A`. Raw download in `data/bis_total_credit_long.csv` |
| Credit from all lenders | Same, from all sectors | `Q.<country>.P.A.M.XDC.A`, same file |
| Deflator | Consumer price index, 2010 = 100, monthly, averaged to quarters | BIS long consumer price series, dataflow `WS_LONG_CPI` (1.0), `M.<country>.628`. Raw download in `data/bis_cpi.csv` |
| Affected share, added countries | Built as for the original 15: bank share of credit × five-bank share, mean of 2005–2007 | Five-bank share from ECB `SSI` (Greece) and BIS CGFS Papers No 60, Annex Table 1.9 (Canada, Japan, Korea). In `data/concentration_added.csv` |

- **Growth rates.** Mean annual growth is 100 × the change in log real credit between two quarter-ends, divided by the number of years. Before: 1995 Q4 to 2007 Q4. After (own date): from the last quarter-end on or before the country's Basel III date to 2019 Q4. After (shared): 2012 Q4 to 2019 Q4.
- **Deflator choice.** Consumer prices, because the BIS publishes them for every country on one basis and at the frequency of the credit data.
- **Countries added (4).** Canada, Japan, Korea, Greece. Each has both credit series from 1995 and a five-bank share for 2005–2007.
- **Countries left out.** Ireland: total credit rises 39% in 2015 Q1 as multinational balance sheets moved there. Czechia, Hungary, Poland: transition economies in the before-window (Czech bank credit falls 18% in 2001 Q3; Polish real credit quadruples 1995–2007). Luxembourg: bank credit series starts in 2003 Q1. Norway, New Zealand: no five-bank share in the ECB or CGFS data. Brazil, China, India, Mexico, Singapore: emerging markets.
- **Breaks seen in the series used.** Canada, bank credit, +20% in 2011 Q4 (securitised mortgages returned to bank balance sheets under new accounting rules); it lies outside both windows. Finland, bank credit, +15% in 2001 Q1, inside the before-window; not adjusted.
- **Japan.** Real credit fell from 1995 to 2007, so its before-window is not a boom.

- **Basel Committee annex, Table A19.1.** Read from the copy of the technical annex in `lending/sources/bcbs2022_annex.pdf`: CET1 coefficient on total lending five years after the global announcement date, −0.0677 (standard error 0.0192), 192 banks, significant at the 1% level.

### Basel III capital rules: date in force

| Jurisdiction | Date | Source | Checked |
|---|---|---|---|
| EU members, including the UK (13 of the 19) | 1 January 2014 | Regulation (EU) No 575/2013, Article 521(2): "This Regulation shall apply from 1 January 2014" | Primary text opened |
| United States | 1 January 2014 | Federal Register, 11 October 2013, final rule: "Mandatory compliance date: January 1, 2014 for advanced approaches banking organizations ...; January 1, 2015 for all other covered banking organizations". The earlier date is used | Primary text opened |
| Switzerland | 1 January 2013 | Basel Committee, RCAP assessment of Basel III regulations: Switzerland, June 2013 | BCBS report opened; FINMA not checked |
| Australia | 1 January 2013 | Basel Committee, RCAP assessment of Basel III regulations in Australia, March 2014 | BCBS report opened; APRA not checked |
| Canada | 1 January 2013 | Basel Committee, RCAP assessment of Basel III regulations: Canada, June 2014 | BCBS report opened; OSFI not checked |
| Japan | 31 March 2013 | Basel Committee, Basel III regulatory consistency assessment (Level 2): Japan, October 2012 | BCBS report opened; it predates the date. JFSA not checked |
| Korea | 1 December 2013 | Basel Committee, RCAP assessment of Basel III risk-based capital regulations: Korea, September 2016 | BCBS report opened; FSC not checked |

- **Variation.** All dates fall within 12 months, and 14 of the 19 countries share 1 January 2014, so results are shown for both the own-date window and a shared 2013–2019 window.
- **Earlier supervisory expectations, not used.** Sweden: authorities announced in November 2011 a 10% common equity Tier 1 ratio for the four major banks from 1 January 2013. UK: the PRA required major banks to hold 7% of risk-weighted assets on the Basel III definition by end-2013.

## Productivity series

- OECD Productivity Database (`DSD_PDB@DF_PDB`): GDP per hour worked, constant prices, USD PPP, and total hours worked. Copy in `data/oecd_gdp_per_hour.csv`.
- ONS series LZVB (dataset PRDY): UK output per hour worked, whole economy, from the 17 November 2026 release. Copy in `data/ons_lzvb.csv`.

## Credit to firms, investment and output per hour (appendix)

Added 27 November 2026. Six countries: United States, United Kingdom, France, Germany, Italy, Spain.
Mean annual log growth in three windows: 1995–2007, 2007–13, 2013–19.

- **Credit to firms.** BIS total credit statistics (WS_TC), `Q.<country>.N.A.M.XDC.A`: credit to
  non-financial corporations from all sectors, market value, domestic currency, adjusted for
  breaks. Deflated by BIS consumer prices (quarterly average), year-end to year-end.
  Saved as `data/bis_credit_firms.csv`.
- **Investment excluding housing.** OECD Economic Outlook (`OECD.ECO.MAD,DSD_EO@DF_EO`), annual:
  gross fixed capital formation, volume (ITV) less housing investment, volume (IHV).
  Saved as `data/oecd_investment.csv`. The OECD business investment series (IBV) is not published
  for Italy or Spain. Where it is published (US, UK, France, Germany), its growth is within
  1 point a year of ITV less IHV in every window. Chain-linked volumes are not additive, so the
  subtraction is approximate; the series also includes government investment.
- **Output per hour.** The OECD series used in section 1.
- Results saved as `data/credit_investment_output.csv`.
- No euro-area row: the investment volumes have different reference years by country and cannot
  be summed.
