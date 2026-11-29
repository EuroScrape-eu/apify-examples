# French public tenders data: BOAMP calls for tenders, awards and open bids, by department

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-public-tenders-boamp-data](https://euroscrape.com/guides/french-public-tenders-boamp-data)*

Construction companies, IT and consulting firms, facility and cleaning services, equipment suppliers, bid consultants and tender-watch software all read the same bulletin: the BOAMP, the official French bulletin of public procurement, where public buyers above the legal thresholds publish their calls for tenders and the names of the winners. The DILA publishes it as open data, notice by notice. This guide gives the counts, the three ways to get the notices and what the bulletin does not contain.

## How many there are (BOAMP open data, 29 October to 28 November 2026)

Notices published over the last 30 days, counted by the department stated in the notice:

| Notice type | Notices |
|---|---|
| Contract notices (calls for tenders) | 10,751 |
| of which still open for bids on 28 November 2026 | 8,830 |
| Contract award notices (winners) | 3,974 |
| Corrections | 730 |
| **All notices** | **15,546** |

Calls for tenders by type of contract: 5,835 services, 2,921 works, 1,993 supplies. By procedure threshold: 5,922 at or above the European thresholds, 4,028 between 90,000 € and the European thresholds, 744 adapted procedures under 90,000 € (MAPA), 32 public-service delegations.

The five departments with the most calls for tenders:

| Department | Calls for tenders | Still open | Works | Services | Supplies |
|---|---|---|---|---|---|
| [Paris (75)](https://euroscrape.com/fr/appels-offres/paris-75) | 665 | 546 | 111 | 431 | 123 |
| [Hauts-de-Seine (92)](https://euroscrape.com/fr/appels-offres/hauts-de-seine-92) | 328 | 264 | 53 | 211 | 64 |
| [Nord (59)](https://euroscrape.com/fr/appels-offres/nord-59) | 327 | 262 | 89 | 180 | 58 |
| Seine-Saint-Denis (93) | 317 | 263 | 64 | 188 | 65 |
| Yvelines (78) | 297 | 238 | 57 | 184 | 56 |

Paris alone publishes 6.2 % of French calls for tenders; the Île-de-France departments dominate services while works weigh most in rural departments (49 % of the notices of the Charente). Every department, with its most active public buyers and its procedure thresholds, is on the [French pages by department](https://euroscrape.com/fr/appels-offres/) and, in English with a JSON copy, on the [data page](https://euroscrape.com/data/france-public-tenders-by-department). The [Rhône (69)](https://euroscrape.com/fr/appels-offres/rhone-69) and the [Gironde (33)](https://euroscrape.com/fr/appels-offres/gironde-33) pages show two large regional markets.

## Three ways to get the notices

**1. The official open data, free.** The DILA publishes every BOAMP notice on [boamp-datadila.opendatasoft.com](https://boamp-datadila.opendatasoft.com/explore/dataset/boamp/) and [data.gouv.fr](https://www.data.gouv.fr/fr/datasets/559390f9c751df0139a453ba) under the Licence Ouverte 2.0, with an API and exports: one record per notice with the buyer, the object, the type of contract, the procedure, the CPV codes, the lots, the estimated value when stated, the bid deadline, the department and the link to the full notice; award notices add the winner and the amount when published. Good when you can query an API (100 records per page) and parse notices whose structure changed over the years.

**2. This week's tenders of a department, in the browser, free.** The [French public tenders tool](https://euroscrape.com/tools/french-public-tenders-this-week) lists the calls for tenders published this week in a department with the object, the buyer and the deadline, and gives a CSV. Nothing to install; the page reads the public API directly. In French: [appels d'offres de la semaine](https://euroscrape.com/fr/outils/appels-offres-semaine).

**3. Filtered export, winners and alerts, no code.** The [EU & UK Public Tenders](https://apify.com/euroscrape/eu-public-tenders?fpr=53ztcw) Actor on Apify reads the BOAMP together with TED (the EU bulletin) and the UK Find a Tender service. Filter by keywords, CPV codes, French departments, contract and procedure types, estimated value, publication dates, buyer keywords, and keep only tenders still open with a minimum number of days to the deadline; in award mode it returns who won, with the winners' company details on request. One clean row per tender: buyer, object, type, procedure, CPV, lots, value, deadline, documents link. Give the run a `monitorName` and schedule it: the next runs return only new tenders, with an alert on Telegram, Slack, Discord or a webhook.

## Example exports and what they cost

| Export | Rows | Cost |
|---|---|---|
| Open works tenders of one department, this month | 30 to 110 | under $0.35 |
| All open French tenders for "logiciel" (software), 30 days | a few hundred | about $1 |
| Every call for tenders of Paris, 30 days | 665 | about $2.00 |
| Award notices of the last 30 days, all France, with winners | 3,974 | about $19.87 |

Prices: $0.003 per tender and $0.005 per award notice, plus $0.003 per run start. No subscription. The counts by department are free on the [department pages](https://euroscrape.com/fr/appels-offres/).

## Who does what with it

- **Bidders** receive the new tenders of their trade and territory each morning, with the deadline, instead of reading the bulletin.
- **Sales teams** read award notices to learn which buyers purchase what, from whom and for how much: the incumbent to displace at the next renewal.
- **Bid consultants and tender-watch vendors** feed their own tools from a clean, filtered flow instead of parsing the raw bulletin.
- **Analysts** compare departments and buyers from the free aggregates.

## What the bulletin does not contain

- **Small contracts below the publication thresholds.** Many purchases under 40,000 € are not published at all, and many adapted procedures appear only on the buyer's own profile platform.
- **Tender documents.** The notice links to the buyer's platform where the documents and the submission form live.
- **A guaranteed estimated value.** The value is stated when the buyer chooses to; award notices more often carry the amount.
- **People.** Notices name public bodies and companies, with a contact service; the department pages and the free tool show aggregates and notices, never a person.

## FAQ

**How many public tenders are published in France each month?**
10,751 calls for tenders were published in the BOAMP between 29 October and 28 November 2026, plus 3,974 award notices and 730 corrections; 8,830 of the calls for tenders were still open on 28 November.

**Which department publishes the most tenders?**
Paris, with 665 calls for tenders in 30 days (546 still open), ahead of the Hauts-de-Seine (328), the Nord (327), the Seine-Saint-Denis (317) and the Yvelines (297).

**Can I see who won a contract?**
Yes. Award notices name the winner and often the amount; the Actor's award mode returns them for a keyword, a buyer or a department, with the winners' company details on request.

**Does it cover European tenders too?**
The BOAMP carries the French notices, including those also sent to TED above the European thresholds (5,922 in the last 30 days). The Actor reads TED and the UK bulletin as well, so one run can cover France, another EU country and the UK.

**Is the data free to reuse?**
Yes. The BOAMP open data is published under the Licence Ouverte 2.0: free reuse, including commercial, with the source mentioned.

*Data source: BOAMP (Bulletin officiel des annonces des marchés publics), DILA, open data, Licence Ouverte 2.0; figures counted on 28 November 2026 for notices published from 29 October to 28 November 2026. Not affiliated with the DILA. A French overview by department is at [/fr/appels-offres/](https://euroscrape.com/fr/appels-offres/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
