# Gross rental yield of French towns, from real sales

`rental_yield.py` runs the [DVF Scraper France](https://apify.com/euroscrape/france-property-prices?fpr=53ztcw) Actor with `includeRentalYield`: every sale of the towns you give, from DVF (the French State's record of notarised sales: price, price per m², surface, rooms, energy rating), with the gross yield it implies at the commune's asking rent from the State's rent map (carte des loyers 2025), and for each town the median gross yield of apartments, by size.

```bash
pip install apify-client
export APIFY_TOKEN=your_token   # https://console.apify.com/settings/integrations
python rental_yield.py --towns Montluçon Saint-Étienne 69003
python rental_yield.py --towns 33000 --years 2024 2025 2026 --types apartment house --max-sales 500
```

Options: `--towns` (town names, postcodes such as `33000`, `69003` for Lyon 3e, or INSEE codes), `--years` (2021 to 2026), `--types` (`apartment`, `house`), `--max-sales` (sales written per town; the summary uses every matching sale), `--out`.

On a run of 30 November 2026, Grenoble came out at a median gross yield of 6.6% over 2,322 apartment sales with a yield: 6.9% for 1 to 2 rooms, 6.3% for 3 rooms or more.

Notes:

- Gross and indicative: the commune's asking rent for a typical home of that type and size, times 12, over the real sale price per m². It is not the rent of the home sold, and nothing is deducted (charges, property tax, vacancy, works).
- Each sale says whether the State rates its rent indicator reliable (`rentIndicatorReliable`); yields above 30% are left empty, as such sales are out of market.
- DVF covers neither Alsace-Moselle (Bas-Rhin, Haut-Rhin, Moselle) nor Mayotte.
- Runs are billed to your own Apify account: $0.0005 per sale plus $0.003 per run, and the first 20 sales of every run are free.
- Already computed for every French town of 10,000+ inhabitants: [French rental yield by town](https://euroscrape.com/tools/french-rental-yield-by-town) (search and map by département).

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
