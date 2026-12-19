The Federal Reserve's balance sheet grew tenfold in 14 years, from $0.9 trillion in August 2008 to a peak of $9.0 trillion in April 2022, as the Fed bought bonds to support the economy after the financial crisis and during the pandemic. It then shrank by more than a quarter, to $6.5 trillion in December 2025, and has grown again since, to $6.75 trillion on 16 December 2026. This dataset gives the Fed's total assets and the main items on both sides of its balance sheet every Wednesday since December 2002, from its weekly H.4.1 release.

## What stands out

- **The pandemic added $2.9 trillion in three months**: total assets rose from $4.3 trillion on 11 March 2020 to $7.2 trillion on 10 June 2020.
- **The Fed is adding Treasury securities, not mortgages.** Since December 2025 its Treasury holdings have risen from $4.2 trillion to $4.6 trillion, while its mortgage-backed securities kept running off, to $1.9 trillion from a peak of $2.7 trillion in 2022.
- **Before 2008 the balance sheet was mostly currency.** In August 2008 Federal Reserve notes were about $0.8 trillion of the $0.9 trillion; on 16 December 2026 bank reserves ($2.9 trillion) were larger than Federal Reserve notes ($2.5 trillion).

## Data

- `data/balance-sheet.csv`: one row per week (Wednesday), from 18 December 2002, in millions of US dollars: total assets; securities held outright, split into Treasury securities, mortgage-backed securities and agency debt; repurchase agreements; loans; and on the other side Federal Reserve notes, bank reserve balances, reverse repurchase agreements and the Treasury's general account.

Values are Wednesday levels as the Fed publishes them in the H.4.1 release, consolidated across the twelve Reserve Banks; the series codes are in `datapackage.json`. Mortgage-backed securities are zero before January 2009, when the Fed began buying them. The columns are the headline lines, not a full breakdown: central bank liquidity swaps (large in 2008 and 2020), unamortized premiums and other assets are left out, so the asset columns do not add up to total assets. The H.4.1 has many more lines (weekly averages, maturity breakdowns, each Reserve Bank); the full package is at the source link.

## Source and licence

Board of Governors of the Federal Reserve System, [H.4.1 Factors Affecting Reserve Balances](https://www.federalreserve.gov/releases/h41/), from its [Data Download Program](https://www.federalreserve.gov/datadownload/) package. Federal Reserve Board data are in the public domain and may be copied and distributed without permission ([disclaimer](https://www.federalreserve.gov/disclaimer.htm)); please cite the Board of Governors of the Federal Reserve System as the source.

## Upkeep

Updated weekly. A GitHub Actions job runs every Friday, after the Fed's Thursday release, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The Fed is retiring the Data Download Program's packages on 31 March 2027; the job will need a new source before then.
