# French property prices data (DVF): every notarized sale, the real €/m² by city

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-property-prices-dvf-data](https://euroscrape.com/guides/french-property-prices-dvf-data)*

Estate agents and valuers, property investors and developers, lenders and insurers, proptech teams, notaries and relocation services all need the same number: what homes actually sold for, not what they were listed at. France publishes it. DVF (Demandes de valeurs foncières) is the State's record of every notarized property sale, with the price, the date, the surface, the number of rooms and the address, released as open data twice a year. This guide gives the figures for 37 cities, the three ways to get the sales and what DVF does not contain.

## What homes sold for (37 cities, sales of 2024 and 2025)

281,398 sales registered in 37 large French cities over 2024 and 2025, counted on the EuroScrape city pages from DVF. Median price per m² of the flats sold, its change from 2024 to 2025, and the median price of a house:

| City | Sales 2024-2025 | Flats, median €/m² | 2024 → 2025 | Houses, median price |
|---|---|---|---|---|
| [Paris](https://euroscrape.com/fr/prix-immobilier-villes/paris) | 59,266 | 9,632 € | +1.4 % | 1,438,000 € |
| [Boulogne-Billancourt](https://euroscrape.com/fr/prix-immobilier-villes/boulogne-billancourt) | 3,120 | 8,235 € | +1.2 % | 2,102,150 € |
| [Montreuil](https://euroscrape.com/fr/prix-immobilier-villes/montreuil) | 2,174 | 5,885 € | +4.3 % | 498,500 € |
| [Annecy](https://euroscrape.com/fr/prix-immobilier-villes/annecy) | 3,564 | 5,120 € | +1.6 % | 670,850 € |
| [Aix-en-Provence](https://euroscrape.com/fr/prix-immobilier-villes/aix-en-provence) | 4,158 | 4,819 € | +0.1 % | 693,700 € |
| [Nice](https://euroscrape.com/fr/prix-immobilier-villes/nice) | 14,778 | 4,793 € | +2.3 % | 636,000 € |
| [Saint-Étienne](https://euroscrape.com/fr/prix-immobilier-villes/saint-etienne) | 5,832 | 1,194 € | +0.5 % | 215,500 € |
| [Perpignan](https://euroscrape.com/fr/prix-immobilier-villes/perpignan) | 4,457 | 1,488 € | +2.1 % | 197,000 € |
| [Limoges](https://euroscrape.com/fr/prix-immobilier-villes/limoges) | 3,942 | 1,504 € | +0.3 % | 160,300 € |
| [Le Mans](https://euroscrape.com/fr/prix-immobilier-villes/le-mans) | 4,620 | 1,930 € | +1.6 % | 175,000 € |
| [Clermont-Ferrand](https://euroscrape.com/fr/prix-immobilier-villes/clermont-ferrand) | 4,342 | 2,102 € | +2.1 % | 204,030 € |
| [Nîmes](https://euroscrape.com/fr/prix-immobilier-villes/nimes) | 4,684 | 2,105 € | +7.6 % | 250,000 € |

Paris alone recorded 59,266 sales, 58,970 of them flats at a median of 390,200 € for 44 m². Flat prices rose most in Nîmes (+7.6 %), Caen (+7.1 %), Marseille (+4.4 %) and fell most in Le Havre (-5.1 %), Amiens (-4.6 %), Bordeaux (-2.7 %). All 37 cities, with flats and houses, surfaces and the share of new builds, are on the [French city pages](https://euroscrape.com/fr/prix-immobilier-villes/); the same table is an open dataset on [Kaggle](https://www.kaggle.com/datasets/euroscrape/france-city-property-prices-2024-2025).

## Three ways to get the sales

**1. The official files, free.** The Ministry of the Economy publishes DVF on [data.gouv.fr](https://www.data.gouv.fr/fr/datasets/demandes-de-valeurs-foncieres/) under the Licence Ouverte 2.0: one file per year, one line per sold lot (a sale with three lots is three lines), with the date, the price, the type of property, the surface, the number of rooms, the land area and the address, for the whole of France except Alsace, Moselle and Mayotte. Etalab also publishes a free map, [app.dvf.etalab.gouv.fr](https://app.dvf.etalab.gouv.fr/), to browse sales parcel by parcel. Good when you can load several million lines a year, group the lots back into sales and compute your own medians; the files arrive about six months after the sales.

**2. One city, in the browser, free.** The [French city pages](https://euroscrape.com/fr/prix-immobilier-villes/) give the medians of each city, flats and houses, with the 2024 to 2025 change and the share of new builds (in French). For the energy label of a home before you buy or let it, the [energy rating check](https://euroscrape.com/fr/outils/dpe-adresse) reads the official DPE base for an address.

**3. Filtered export around an address, no code.** The [DVF France Scraper](https://apify.com/euroscrape/france-property-prices?fpr=53ztcw) Actor on Apify returns the sales of a city, a postcode or a radius around an address, filtered by years, property type, surface, price, number of rooms and new or old build, one clean row per sale: date, price, €/m², type, surface, rooms, land, address, with the energy label of the home and an estimated rental yield on request. A summary row gives the median €/m² and the number of sales of each location. Give the run a `monitorName` and schedule it: the next runs return only the sales published since the previous run, which is how an agency learns of every new sale on its patch when the State releases a batch.

## Example exports and what they cost

| Export | Sales | Cost |
|---|---|---|
| All sales within 500 m of an address, 2024-2025 | 200 to 2,000 | $0.10 to $1 |
| Every flat sold in Bordeaux in 2025 | a few thousand | about $2 |
| Every sale in Paris, 2024-2025 | 59,266 | about $29.63 |
| Comparable sales for one valuation (same street, same type) | 10 to 50 | under $0.03 |

Prices: $0.0005 per sale and $0.003 per run start; the summary rows are free. No subscription. The city medians are free on the [city pages](https://euroscrape.com/fr/prix-immobilier-villes/).

## Who does what with it

- **Agents and valuers** pull the comparable sales of a street or a radius for a valuation report, with the real price paid and the date.
- **Investors and developers** compare €/m² between cities and districts, follow the 2024 to 2025 change and spot where new builds weigh in the market.
- **Lenders and insurers** check a declared value against the sales around the property.
- **Proptech and data teams** feed estimation models from the official record instead of listing prices.
- **Journalists and local authorities** read the medians by city from the free pages.

## What DVF does not contain

- **Buyers and sellers.** DVF records the transaction and the property, never the parties; no name appears in the files, the pages or the Actor.
- **Alsace, Moselle and Mayotte**, whose land registry (livre foncier) is separate.
- **The last six months.** The State releases DVF in April and October, each time up to the end of the previous half-year; a sale signed last week is not in it yet.
- **Listing prices, photos or energy labels.** DVF is the notarized price; the energy label comes from the DPE base, which the Actor can join to each sale, and photos only from listings.
- **Reliable prices for mixed sales.** A sale that bundles several lots (a flat, a cellar, a parking space) carries one price for all; the Actor groups the lots of a sale and flags the ambiguous ones.

## FAQ

**Is DVF the real sale price?**
Yes. DVF comes from the notarized deeds registered by the tax administration: the price actually paid, the date of the deed and the property, not an advertised price or an estimate.

**How recent is the data?**
Two releases a year, in April and October, each covering sales up to the end of the previous half-year. The city pages and the Actor follow each release; a scheduled run with a monitor name delivers only the newly published sales.

**Which French city has the most expensive flats?**
Among the 37 cities counted, Paris (9,632 € per m² in 2024-2025), then Boulogne-Billancourt (8,235 €) and Montreuil (5,885 €); the cheapest are Saint-Étienne (1,194 €) and Perpignan (1,488 €).

**Can I get the sales around one address?**
Yes. The Actor takes an address and a radius in metres and returns every sale within it for the years you choose, with the median €/m² of the circle in a free summary row.

**Is it legal to use for business?**
DVF is open data under the Licence Ouverte 2.0 and contains no personal data: reuse, including commercial, is free with the source mentioned. The address of a sold property is part of the public record of the transaction.

*Data source: DVF (Demandes de valeurs foncières), Ministry of the Economy, data.gouv.fr, Licence Ouverte 2.0; city figures computed by EuroScrape from the sales of 2024 and 2025 in 37 cities. Not affiliated with the Ministry. A French overview by city is at [/fr/prix-immobilier-villes/](https://euroscrape.com/fr/prix-immobilier-villes/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
