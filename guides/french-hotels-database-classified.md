# French hotels database: every classified hotel and campsite, by stars and department

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-hotels-database-classified](https://euroscrape.com/guides/french-hotels-database-classified)*

Linen and laundry services, food and beverage suppliers, booking and PMS software, energy brokers, insurers, recruiters and renovation contractors all sell to the same customers: French hotels and campsites. France publishes an official register of the ones that hold a star classification, with the stars, the capacity, the address, the website and the classification date of each establishment. This guide gives the counts, the three ways to get the list, and what the register does not contain.

## How many there are (official register, 28 November 2026)

Counts from the Atout France list of classified tourist accommodation, read on 28 November 2026 (21,380 lines, 21,378 with a usable French postcode):

| Type | Establishments |
|---|---|
| Hotels | 13,266 |
| Campsites | 5,687 |
| Tourist residences | 1,600 |
| Holiday villages | 535 |
| Residential leisure parks | 169 |
| Collective hostels | 121 |
| **All types** | **21,378** |

Declared capacity: 4,451,422 guests, 611,473 hotel rooms and 760,030 camping pitches.

Hotels by star rating:

| Stars | Hotels | Share |
|---|---|---|
| 5 stars | 547 | 4.1 % |
| 4 stars | 2,756 | 20.8 % |
| 3 stars | 6,465 | 48.7 % |
| 2 stars | 3,044 | 22.9 % |
| 1 star | 454 | 3.4 % |

The five departments with the most classified establishments:

| Department | Establishments | Hotels | Campsites |
|---|---|---|---|
| [Paris (75)](https://euroscrape.com/fr/hebergements-classes/paris-75) | 1,667 | 1,593 | 1 |
| [Savoie (73)](https://euroscrape.com/fr/hebergements-classes/savoie-73) | 669 | 341 | 74 |
| [Var (83)](https://euroscrape.com/fr/hebergements-classes/var-83) | 659 | 368 | 200 |
| [Alpes-Maritimes (06)](https://euroscrape.com/fr/hebergements-classes/alpes-maritimes-06) | 615 | 496 | 46 |
| [Haute-Savoie (74)](https://euroscrape.com/fr/hebergements-classes/haute-savoie-74) | 579 | 388 | 79 |

Paris alone holds 706 of the 3,303 four and five star hotels. Every department is on the [French pages by department](https://euroscrape.com/fr/hebergements-classes/) and, in English with a JSON copy, on the [data page](https://euroscrape.com/data/france-classified-accommodation-by-department).

A classification is valid for five years, so a recent date often means an opening, a takeover or a renovation. 2,383 classifications were granted in 2026 so far, against 2,085 in 2025, and 422 in the last 30 days: a weekly list of newly classified establishments is a prospecting list of hotels that are investing right now.

## Three ways to get the list

**1. The official file, free.** Atout France publishes the whole register as one CSV on [data.gouv.fr](https://www.data.gouv.fr/fr/datasets/59c36c6a88ee3826d5998a35) under the Licence Ouverte 2.0: about 3.7 MB, one line per establishment, semicolon-separated, UTF-8 with a byte-order mark, dates written as day/month/year. Columns: classification date, type, stars, trade name, address, postcode, town, website, type of stay, capacity, rooms, pitches, housing units. Good when you want everything and can clean a CSV: town names are in capitals and Paris, Lyon and Marseille are split by arrondissement.

**2. One town, in the browser, free.** The [classified hotels and campsites tool](https://euroscrape.com/tools/classified-hotels-france) lists the establishments of a French town with their stars and capacity and gives a CSV. Nothing to install; the page reads the public data directly. In French: [hôtels et campings classés d'une commune](https://euroscrape.com/fr/outils/hotels-campings-classes).

**3. Filtered export and monitoring, no code.** The [France Classified Hotels & Campsites](https://apify.com/euroscrape/france-classified-accommodation?fpr=53ztcw) Actor on Apify filters the register by accommodation type, star rating, department, postcode, town, minimum capacity and classification date, and returns one clean row per establishment: name, type, stars, address, postcode, town, website, capacity, rooms or pitches, classification date. Give the run a `monitorName` and schedule it weekly: it then delivers only the establishments it has never delivered before, which is how you receive the newly classified hotels of your region every Monday.

## Example exports and what they cost

| Export | Establishments | Cost |
|---|---|---|
| All 4 and 5 star hotels in France | 3,303 | about $9.91 |
| Every classified establishment in Paris | 1,667 | about $5.00 |
| Campsites of the Var (83) | 200 | about $0.60 |
| Hotels classified in the last 30 days (all France) | fewer than 422 | under $1.27 |

Prices: $0.003 per establishment and $0.003 per run start; the first 10 establishments of every run are free. No subscription. The same figures, counted every week, are free on the [department pages](https://euroscrape.com/fr/hebergements-classes/).

## What the register does not contain

- **Unclassified hotels.** The classification is voluntary. Many independent and budget hotels never apply, and a hotel whose five-year classification lapsed drops out of the list until it is renewed. For every hotel company, classified or not, use the company register instead: the [French restaurants database guide](https://euroscrape.com/guides/french-restaurants-database) shows the method with restaurants; hotels are activity code 55.10Z.
- **Furnished tourist rentals and bed and breakfasts.** Furnished rentals (meublés de tourisme) are classified by other accredited bodies and are not in this file; guest houses have no star scheme.
- **Contacts.** The register gives the business address and the website, not e-mails or phone numbers, and names no person. Owner or manager names, SIREN numbers and company accounts come from the company register, which the [French Companies](https://apify.com/euroscrape/france-companies?fpr=53ztcw) Actor returns by activity code and department.
- **Prices and availability.** For room rates night by night, use [Google Hotels Prices](https://apify.com/euroscrape/google-hotels-prices?fpr=53ztcw) or read the [Google Hotels API guide](https://euroscrape.com/guides/google-hotels-api).

## FAQ

**Is every French hotel in the list?**
No. Only establishments that applied for and obtained an Atout France classification are listed, 13,266 hotels on 28 November 2026. Unclassified hotels, bed and breakfasts and furnished rentals are absent. For all hotel companies, classified or not, export the official company register by activity code 55.10Z.

**How often is the register updated?**
Atout France republishes the file continuously as classifications are granted; the EuroScrape counts by department are refreshed weekly, and a scheduled Actor run with a monitor name delivers only the establishments classified since the previous run.

**Which department has the most 4 and 5 star hotels?**
Paris, with 706 of the 3,303 four and five star hotels counted on 28 November 2026, ahead of the Alpes-Maritimes (195) and the Bouches-du-Rhône (109).

**Can I use it for sales prospecting?**
Yes. The register is open data under the Licence Ouverte 2.0 and describes businesses, not people: trade name, business address, website, stars and capacity. It contains no personal data. Mention the source when you republish it.

**Does it work for campsites only?**
Yes: set the accommodation type to campsites, optionally a minimum number of pitches through the capacity filter, and a region. The Vendée (310), the Charente-Maritime (255), the Ardèche (218), the Hérault (206) and the Var (200) hold the largest campsite counts; each department page lists them.

*Data source: Atout France, list of classified tourist accommodation, data.gouv.fr, Licence Ouverte 2.0; figures read on 28 November 2026. Not affiliated with Atout France. A French overview by department is at [/fr/hebergements-classes/](https://euroscrape.com/fr/hebergements-classes/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
