# French food hygiene inspections data: restaurants, food shops and canteens, by department and rating

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-restaurant-hygiene-inspections-data](https://euroscrape.com/guides/french-restaurant-hygiene-inspections-data)*

Food-safety consultants and HACCP trainers, pest-control and cleaning companies, insurers, restaurant franchisors watching their network, suppliers of hygiene equipment and local journalists all read the same source: the official results of French food hygiene inspections, published by the Ministry of Agriculture under the Alim'confiance scheme. Every inspection of a restaurant, bakery, butcher, caterer, canteen, supermarket or farm producer gets one of four ratings, and the results stay public for twelve months. This guide gives the counts, the three ways to get the data and what it does not contain.

## How many there are (official results, 12 months to 27 November 2026)

Inspections published by Alim'confiance between 29 November 2025 and 27 November 2026, read on 28 November 2026: **70,901 inspections**, of which 69,238 carry a postcode in one of the 104 departments counted on the pages linked below.

| Rating | Inspections | Share |
|---|---|---|
| Very satisfactory (très satisfaisant) | 16,113 | 22.7 % |
| Satisfactory (satisfaisant) | 48,611 | 68.6 % |
| To be improved (à améliorer) | 4,195 | 5.9 % |
| Urgent corrective action (à corriger de manière urgente) | 319 | 0.4 % |

By type of establishment (the five activity filters of the scheme):

| Activity | Inspections |
|---|---|
| Restaurants | 32,577 |
| Food trades: bakers, butchers, caterers, fishmongers | 14,326 |
| Collective catering: canteens, care homes, hospitals | 6,751 |
| Supermarkets and general food shops | 5,786 |
| Farm producers | 1,259 |

The five departments with the most inspections:

| Department | Inspections | Very satisfactory | To improve or urgent | Restaurants |
|---|---|---|---|---|
| [Paris (75)](https://euroscrape.com/fr/controles-sanitaires/paris-75) | 5,105 | 1,588 | 249 | 2,833 |
| [Rhône (69)](https://euroscrape.com/fr/controles-sanitaires/rhone-69) | 2,286 | 547 | 94 | 1,108 |
| [Bouches-du-Rhône (13)](https://euroscrape.com/fr/controles-sanitaires/bouches-du-rhone-13) | 2,210 | 483 | 196 | 1,343 |
| [Var (83)](https://euroscrape.com/fr/controles-sanitaires/var-83) | 2,033 | 735 | 106 | 1,294 |
| [Nord (59)](https://euroscrape.com/fr/controles-sanitaires/nord-59) | 1,986 | 270 | 179 | 944 |

Ratings differ a lot from one department to another. Among departments with at least 300 inspections, the share of results rated "to be improved" or "urgent" is highest in the Orne (20.1 % of 368), the Calvados (13.3 % of 558) and the Hautes-Pyrénées (13.0 % of 368); the share of "very satisfactory" is highest in the Marne (52.5 % of 509), the Haute-Corse (46.2 % of 481) and the Moselle (45.1 % of 1,030). Every department, with its ratings by activity and the towns with the most low ratings, is on the [French pages by department](https://euroscrape.com/fr/controles-sanitaires/) and, in English with a JSON copy, on the [data page](https://euroscrape.com/data/france-food-hygiene-by-department).

## Three ways to get the data

**1. The official open data, free.** The Ministry of Agriculture publishes the Alim'confiance results on [data.gouv.fr](https://www.data.gouv.fr/fr/datasets/5593aab9c751df35d8a453ba) under the Licence Ouverte 2.0: one line per inspection with the establishment name, SIRET, address, postcode, town, activity, inspection date, rating and the approval number when the establishment has one. The file is a rolling twelve months: results older than a year disappear, so keep your own history if you need trends. Good when you can clean a 70,000-line file and want everything at once.

**2. One town, in the browser, free.** The [restaurant hygiene inspections tool](https://euroscrape.com/tools/restaurant-hygiene-france) lists the inspections of a French town with the rating, the activity and the date, and gives a CSV. Nothing to install; the page reads the public API directly. In French: [contrôles sanitaires des restaurants d'une commune](https://euroscrape.com/fr/outils/controles-sanitaires-restaurants).

**3. Filtered export and monitoring, no code.** The [France Food Hygiene Inspections](https://apify.com/euroscrape/france-food-hygiene?fpr=53ztcw) Actor on Apify filters the results by department, postcode or town, activity, rating and inspection date (`inspectedSinceDays`), and returns one clean row per inspection: establishment, SIRET, address, postcode, town, INSEE code, department, region, inspection date, rating in English and French, inspection context and approval number. Companies and public bodies are identified; sole traders and other individuals are not: the name, SIRET and address are returned only for legal entities verified in the French business register, and no manager is ever named. Give the run a `monitorName` and schedule it weekly: the next runs return only inspections published since the previous run.

## Example exports and what they cost

| Export | Inspections | Cost |
|---|---|---|
| Every result rated "to be improved" or "urgent", France, 12 months | 4,514 | about $13.54 |
| Every inspection in Paris, 12 months | 5,105 | about $15.32 |
| Restaurants of the Var (83), 12 months | 1,294 | about $3.88 |
| New inspections of one department, each week | a few dozen | a few cents |

Prices: $0.003 per inspection and $0.003 per run start; the first 10 inspections of every run are free. No subscription. The counts by department are free on the [department pages](https://euroscrape.com/fr/controles-sanitaires/).

## Who does what with it

- **Consultants, trainers and cleaning or pest-control companies** work from the 4,514 results rated "to be improved" or "urgent" of the last twelve months: establishments that must act before the follow-up inspection. A weekly monitor on a region delivers the new ones.
- **Franchisors and multi-site operators** monitor their own establishments by SIRET or name and react before a bad rating spreads.
- **Insurers and lenders** read the rating history of an applicant's establishments.
- **Suppliers of hygiene equipment and food-safety software** build regional prospect lists by activity: 6,751 collective-catering inspections point at canteens and care homes, for example.
- **Journalists and local authorities** compare departments and towns; the department pages give the aggregates without naming anyone.

## What the data does not contain

- **Establishments never inspected or inspected more than a year ago.** The scheme publishes each result for twelve months; an establishment that was not inspected in that window is simply absent, which says nothing about its hygiene.
- **The detail of the findings.** Only the overall rating is public, not the inspection report.
- **Individuals.** Sole traders are published by the Ministry but the Actor withholds their name, SIRET and address; the department pages and the free tool show aggregates and establishments respectively, never a manager's name.
- **Ratings and reviews from customers.** For public opinion, use a Google Maps tool; for the company behind an establishment (legal form, size, accounts), use the [French Companies](https://apify.com/euroscrape/france-companies?fpr=53ztcw) Actor by SIRET.

## FAQ

**How many restaurants are inspected in France each year?**
Alim'confiance published 32,577 restaurant inspections in the twelve months to 27 November 2026, out of 70,901 inspections of all food establishments; 22.7 % of all results were "very satisfactory" and 6.4 % were "to be improved" or "urgent".

**Which department has the most food hygiene inspections?**
Paris, with 5,105 inspections in twelve months (2,833 of them restaurants), ahead of the Rhône (2,286), the Bouches-du-Rhône (2,210), the Var (2,033) and the Nord (1,986).

**Can I get only the badly rated establishments?**
Yes. Filter on the ratings "to be improved" and "urgent corrective action": 4,514 results in the last twelve months. Schedule the run with a monitor name to receive only the new ones each week.

**Are the establishment names public?**
Yes for companies and public bodies: the Ministry publishes the name, SIRET and address with each result. The Actor returns them only for legal entities verified in the business register and never returns a manager's name; sole traders are anonymised.

**How long do the results stay available?**
Twelve months after the inspection. The official file is a rolling window, so an export made today is the only record you will have of these results next year; a scheduled monitor builds that history for you.

*Data source: Alim'confiance, Ministry of Agriculture (DGAL), data.gouv.fr, Licence Ouverte 2.0; figures read on 28 November 2026 for inspections published between 29 November 2025 and 27 November 2026. Not affiliated with the Ministry. A French overview by department is at [/fr/controles-sanitaires/](https://euroscrape.com/fr/controles-sanitaires/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
