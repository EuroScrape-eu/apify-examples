# New French associations data: every creation, change and dissolution published in the official journal, by department

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-associations-registry-data](https://euroscrape.com/guides/french-associations-registry-data)*

Membership and accounting software for non-profits, banks and insurers with association accounts, fundraising and event platforms, printers and equipment suppliers, sports and culture federations, local authorities and journalists all watch the same source: the official journal of associations (JOAFE), where every French association under the 1901 law is published when it is created, changes its name, purpose or office, or dissolves. The DILA publishes it as open data, notice by notice. This guide gives the counts, the three ways to get the notices and what the journal does not contain.

## How many there are (JOAFE open data, 29 October to 28 November 2026)

Notices published over the last 30 days, counted by department of the registered office (99 departments; Alsace and Moselle associations follow a local law and are not published in the JOAFE):

| Notice type | Notices |
|---|---|
| Creations | 6,759 |
| Modifications (name, purpose or office) | 2,889 |
| Dissolutions | 1,229 |

319 of the new associations (5 %) declared a website. For every 100 associations created, 18 were dissolved over the same period.

Fields of activity of the new associations:

| Field | New associations |
|---|---|
| Culture and artistic practice | 1,859 |
| Sports and outdoor activities | 1,158 |
| Leisure clubs | 800 |
| Alumni, friendly and affinity groups | 774 |
| Environment and living conditions | 477 |
| Education and training | 472 |
| Socio-cultural action | 350 |
| Health | 275 |

The five departments with the most new associations:

| Department | Creations | Dissolutions |
|---|---|---|
| [Paris (75)](https://euroscrape.com/fr/associations/paris-75) | 422 | 42 |
| [Bouches-du-Rhône (13)](https://euroscrape.com/fr/associations/bouches-du-rhone-13) | 222 | 18 |
| [Nord (59)](https://euroscrape.com/fr/associations/nord-59) | 212 | 40 |
| [Gironde (33)](https://euroscrape.com/fr/associations/gironde-33) | 208 | 51 |
| Haute-Garonne (31) | 176 | 71 |

Paris alone accounts for 6.2 % of the creations. Every department, with its fields of activity and most active towns, is on the [French pages by department](https://euroscrape.com/fr/associations/) and, in English with a JSON copy, on the [data page](https://euroscrape.com/data/france-new-associations-by-department); the [Rhône (69)](https://euroscrape.com/fr/associations/rhone-69) and [Hérault (34)](https://euroscrape.com/fr/associations/herault-34) pages show two other large markets.

## Three ways to get the notices

**1. The official open data, free.** The DILA publishes the JOAFE on [journal-officiel-datadila.opendatasoft.com](https://journal-officiel-datadila.opendatasoft.com/explore/dataset/jo_associations/) and [data.gouv.fr](https://www.data.gouv.fr/fr/datasets/53ca2be2a3a7294a1ddd7847) under the Licence Ouverte 2.0, with an API and exports: one record per notice with the type (creation, modification, dissolution), the association's name and RNA number, its declared purpose, its field of activity, the town and department of its registered office, the website when declared and the publication date. Good when you can query an API (100 records per page) and classify purposes yourself.

**2. This week's new associations, in the browser, free.** The [new French associations tool](https://euroscrape.com/tools/new-french-associations) lists the associations created this week in a department with their purpose and website, and gives a CSV. Nothing to install; the page reads the public API directly. In French: [nouvelles associations de la semaine](https://euroscrape.com/fr/outils/nouvelles-associations).

**3. Filtered export and monitoring, no code.** The [French Associations](https://apify.com/euroscrape/french-associations?fpr=53ztcw) Actor on Apify filters the journal by notice type, department, field of activity, keywords in the purpose and publication dates, and returns one clean row per notice: RNA number, name, declared purpose, field of activity, registered office address, postcode, town, department, GPS position, website when declared, notice type and dates. Give the run a `monitorName` and schedule it weekly: the next runs return only the notices published since the previous run, which is how a software vendor or a bank receives every new sports club or cultural association of its region each Monday.

## Example exports and what they cost

| Export | Notices | Cost |
|---|---|---|
| New associations of one department, each week | 10 to 100 | under $0.30 |
| All new sports associations in France, 30 days | 1,158 | about $3.47 |
| Every new association in France, 30 days | 6,759 | about $20.28 |
| Dissolutions of the last 30 days, all France | 1,229 | about $3.69 |

Prices: $0.003 per notice and $0.003 per run start. No subscription. The counts by department are free on the [department pages](https://euroscrape.com/fr/associations/).

## Who does what with it

- **Software and service vendors for non-profits** (membership, accounting, insurance, banking, event ticketing) reach an association in its first weeks, when it opens its bank account, buys its insurance and chooses its tools.
- **Federations and local authorities** spot new clubs and cultural groups in their territory.
- **Suppliers of equipment, printing and venues** build lists by field of activity: 1,158 new sports associations in 30 days, 1,859 cultural ones.
- **Researchers and journalists** compare departments and fields from the free aggregates, and read the dissolution rate.

## What the journal does not contain

- **People.** A JOAFE notice names the association, not its officers or members; the Actor and the free tool return no person.
- **Contact details other than the website.** The notice gives the registered office address and, when declared, a website; no e-mail or phone is published in the source.
- **Alsace and Moselle associations**, registered under local law at the courts: the Bas-Rhin, Haut-Rhin and Moselle are absent from the counts.
- **Finances and membership.** The journal publishes declarations, not accounts; associations above the legal thresholds publish their accounts in a separate journal.

## FAQ

**How many associations are created in France each month?**
6,759 were published in the JOAFE between 29 October and 28 November 2026, against 1,229 dissolutions and 2,889 modifications over the same 30 days.

**Which department creates the most associations?**
Paris, with 422 in 30 days (6.2 % of the total), ahead of the Bouches-du-Rhône (222), the Nord (212), the Gironde (208) and the Haute-Garonne (176).

**Can I get only sports clubs, or only cultural associations?**
Yes. Each notice carries an official field of activity; filter on it with the Actor, or add keywords from the declared purpose (for example "football" or "théâtre").

**Does it include the officers of an association?**
No. The JOAFE names the association and its purpose only; the Actor returns no person. For the legal entity behind a large association (SIREN, accounts), use the company register.

**Is it legal to prospect new associations with this data?**
The journal is open data under the Licence Ouverte 2.0 and describes legal entities, not people. Mention the source when you republish it, and follow the rules on commercial e-mail to organisations.

*Data source: Journal officiel des associations et fondations d'entreprise (JOAFE), DILA, open data, Licence Ouverte 2.0; figures counted on 28 November 2026 for notices published from 29 October to 28 November 2026. Not affiliated with the DILA. A French overview by department is at [/fr/associations/](https://euroscrape.com/fr/associations/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
