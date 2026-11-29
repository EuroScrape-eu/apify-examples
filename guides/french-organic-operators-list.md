# French organic operators list: every certified farm, processor and distributor, by department and product

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-organic-operators-list](https://euroscrape.com/guides/french-organic-operators-list)*

Organic food brands and wholesalers sourcing suppliers, retailers looking for local producers, packaging and farm-input suppliers, certification and audit firms, agricultural banks and insurers, export agents and agri-tech vendors all need the same list: the French businesses that hold a valid organic certificate, by activity, product and territory. Agence Bio, the public agency for organic farming, publishes that directory as open data. This guide gives the counts, the three ways to get the list and what it does not contain.

## How many there are (official directory, 28 November 2026)

Operators whose certificate is in force (status "engagée"), counted by the department of their head office on 28 November 2026: **86,731 certified operators**, out of 138,605 records in the directory (the rest are operators whose certification ended). An operator can hold several activities.

| Activity | Certified operators |
|---|---|
| Production (farms) | 61,895 |
| Processing (préparation) | 42,104 |
| Distribution (wholesale and retail) | 20,273 |
| Storage | 7,120 |
| Import | 900 |
| Export | 535 |
| Catering | 132 |

The five departments with the most certified operators:

| Department | Certified operators | Farms | Processors | Distributors |
|---|---|---|---|---|
| [Drôme (26)](https://euroscrape.com/fr/bio/drome-26) | 2,266 | 1,802 | 1,300 | 484 |
| [Gironde (33)](https://euroscrape.com/fr/bio/gironde-33) | 2,217 | 1,326 | 1,447 | 719 |
| [Loire-Atlantique (44)](https://euroscrape.com/fr/bio/loire-atlantique-44) | 2,147 | 1,484 | 1,010 | 591 |
| [Gers (32)](https://euroscrape.com/fr/bio/gers-32) | 2,098 | 1,930 | 345 | 139 |
| [Hérault (34)](https://euroscrape.com/fr/bio/herault-34) | 2,086 | 1,528 | 1,218 | 417 |

The map differs by activity. Organic farms are densest in the Gers (1,930), the Drôme (1,802) and the Gard (1,573); processors in the Gironde (1,447), the Drôme (1,300) and the Hérault (1,218); distributors in the Gironde (719), Paris (657) and the Loire-Atlantique (591). The products declared most often are permanent grassland (32,405 operators), temporary grassland (21,874), wine grapes (9,004), lucerne (8,231) and soft wheat (6,110): organic France is first a country of livestock and vineyards. Every department, with its activities and most declared products, is on the [French pages by department](https://euroscrape.com/fr/bio/) and, in English with a JSON copy, on the [data page](https://euroscrape.com/data/france-organic-operators-by-department).

## Three ways to get the list

**1. The official directory, free.** Agence Bio publishes its directory of operators on opendata.agencebio.org and [data.gouv.fr](https://www.data.gouv.fr/fr/datasets/622f52bb6b1fe2b127f0ce64) under the Licence Ouverte 2.0, as a download and an API: one record per operator with the business name, SIRET, activities, products, certifier, certification status and dates, address and GPS position, sales channels and website. Good when you can handle 138,000 records, keep only the valid certificates and split the product codes yourself.

**2. One department, in the browser, free.** The [organic operators tool](https://euroscrape.com/tools/organic-operators-france) lists the certified operators of a French department with their products, website and sales channels, and gives a CSV. Nothing to install; the page reads the public API directly. In French: [opérateurs bio d'un département](https://euroscrape.com/fr/outils/operateurs-bio).

**3. Filtered export and monitoring, no code.** The [France Organic Operators Directory](https://apify.com/euroscrape/france-organic-operators?fpr=53ztcw) Actor on Apify filters the directory by activity, department, product, business name or SIRET, keeps only operators with a valid certificate (`onlyActive`) or only those selling to consumers (`sellsToConsumers`), and returns one clean row per operator: business name, SIRET, NAF code, address, GPS coordinates, certifier, certification status and dates, activities, products and sales channels, website. No phone number and no manager name are returned. Give the run a `monitorName` and schedule it: the next runs return only new or updated operators, which is how you learn of a farm or workshop that just got certified in your region.

## Example exports and what they cost

| Export | Operators | Cost |
|---|---|---|
| Every certified organic distributor in France | 20,273 | about $60.82 |
| Every organic wine-grape grower | 9,004 | about $27.01 |
| All certified operators of the Drôme (26) | 2,266 | about $6.80 |
| Organic distributors in Paris | 657 | about $1.97 |
| New certifications in one region, each month | a few dozen | a few cents |

Prices: $0.003 per operator and $0.003 per run start; the first 10 operators of every run are free. No subscription. The counts by department are free on the [department pages](https://euroscrape.com/fr/bio/).

## Who does what with it

- **Brands, wholesalers and buyers** build supplier lists by product and region: organic soft-wheat growers of one department, egg producers, honey producers, wine estates.
- **Retailers and restaurants** find producers that sell to consumers nearby, with the `sellsToConsumers` filter and the sales channels of each operator.
- **Input, packaging and equipment suppliers, banks and insurers** prospect certified farms and workshops, and watch the newly certified ones.
- **Certification and audit firms** read the certifier of each operator and the certificates coming to term.
- **Analysts and journalists** compare departments and products from the free aggregates.

## What the directory does not contain

- **Conventional farms and shops.** Only operators certified organic, present or past, are listed; a farm in conversion appears once its certifier has registered it.
- **Contacts other than the address and website.** The directory gives no phone number; the Actor returns none and never names a manager. For the company behind an operator (legal form, headcount, accounts, directors), use the [French Companies](https://apify.com/euroscrape/france-companies?fpr=53ztcw) Actor by SIRET.
- **Volumes and prices.** The directory says what an operator is certified for, not how much it produces or sells.
- **Products in other languages.** Product names are the French labels of Agence Bio; the Actor keeps them as published.

## FAQ

**How many organic farms are there in France?**
61,895 operators held a valid organic certificate for a production activity on 28 November 2026, out of 86,731 certified operators of all activities. The Gers (1,930), the Drôme (1,802) and the Gard (1,573) have the most.

**Does the list give the products of each operator?**
Yes. Each record lists the certified products with the labels of Agence Bio, from permanent grassland and soft wheat to wine grapes, fresh bread or honey, so an export can be filtered by product as well as by department and activity.

**Can I get only operators that sell directly to consumers?**
Yes. The directory records the sales channels of each operator; the Actor's `sellsToConsumers` filter keeps farm shops, markets and online sellers.

**How do I find newly certified operators?**
Schedule the Actor with a monitor name on your departments or products: each run compares with the previous ones and delivers only operators that are new or whose record changed, with an optional alert on Telegram, Slack, Discord or a webhook.

**Is the data free to reuse for prospecting?**
The directory is open data under the Licence Ouverte 2.0 and describes businesses: name, SIRET, address, products and website, with no personal data. Mention the source when you republish it.

*Data source: Agence Bio, directory of certified organic operators, opendata.agencebio.org and data.gouv.fr, Licence Ouverte 2.0; figures read on 28 November 2026. Not affiliated with Agence Bio. A French overview by department is at [/fr/bio/](https://euroscrape.com/fr/bio/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
