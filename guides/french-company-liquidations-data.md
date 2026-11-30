---
lang: en
title: "French Company Liquidations Data: BODACC by Department"
description: >-
  Get every French company liquidation and receivership from the official gazette (BODACC): 4,716 liquidations and 1,783 receiverships in 30 days, 53,838 liquidations over 12 months, by department; free sources, a browser tool and a no-code export with monitoring.
---
# French company liquidations data: every judgment published in the official gazette (BODACC), by department

Credit insurers and trade-credit teams, suppliers who sell on credit, debt collectors, buyers of liquidation assets, restructuring consultants, lenders and journalists all watch the same source: the BODACC, the official French gazette of commercial notices, where every judgment opening a receivership or a judicial liquidation is published within days, next to company creations and deregistrations. The DILA publishes it as open data, notice by notice. This guide gives the counts, the three ways to get the judgments and what the gazette does not contain.

## How many there are (BODACC, 31 October 2026 to 29 November 2026)

Notices published over the last 30 days, counted by the department stated in the notice (102 departments and territories):

| Notice | Count |
|---|---|
| Judgments opening a judicial liquidation | 4,716 |
| Judgments opening a receivership (redressement judiciaire) | 1,783 |
| Company creations | 53,356 |
| Deregistrations (radiations) | 41,538 |

That is 8.8 liquidations for every 100 company creations. Over the last 12 complete months (November 2025 to October 2026), the BODACC published **53,838 liquidation openings** and **21,009 receivership openings**, against 583,530 creations.

| Month | Liquidations | Receiverships | Creations |
|---|---|---|---|
| May 2026 | 4,072 | 1,627 | 43,090 |
| June 2026 | 4,569 | 1,786 | 47,549 |
| July 2026 | 4,583 | 1,917 | 48,620 |
| August 2026 | 1,967 | 784 | 46,589 |
| September 2026 | 4,349 | 1,530 | 50,893 |
| October 2026 | 5,505 | 2,341 | 62,504 |

August is low every year: the commercial courts sit less during the judicial holidays, and the judgments are published in September and October.

The departments with the most liquidations over the 30 days:

| Department | Liquidations | Receiverships | Creations | Liquidations per 100 creations |
|---|---|---|---|---|
| Paris (75) | 400 | 96 | 4,677 | 8.6 |
| Gironde (33) | 213 | 52 | 1,196 | 17.8 |
| Nord (59) | 206 | 61 | 1,844 | 11.2 |
| Seine-Saint-Denis (93) | 188 | 46 | 1,836 | 10.2 |
| Essonne (91) | 178 | 22 | 1,237 | 14.4 |
| Rhône (69) | 173 | 29 | 1,938 | 8.9 |

Relative to creations, the ratio is highest in the Vosges (22.8), the Tarn (18.7), the Gironde (17.8), the Puy-de-Dôme (17.0) and lowest in the Val-d'Oise (5.5), the Pyrénées-Atlantiques (5.3), the Alpes-Maritimes (4.1). The Bas-Rhin, Haut-Rhin and Moselle publish far fewer notices under their local legal regime: treat those three departments as incomplete. Every department, with its month-by-month series, is on the [French pages by department](https://euroscrape.com/fr/liquidations/) and, in English, on the [data page](https://euroscrape.com/data/france-liquidations-by-department), recounted every day.

## Three ways to get the judgments

**1. The official open data, free.** The DILA publishes the BODACC on [bodacc-datadila.opendatasoft.com](https://bodacc-datadila.opendatasoft.com/explore/dataset/annonces-commerciales/) and [data.gouv.fr](https://www.data.gouv.fr/) under the Licence Ouverte 2.0, with an API and exports: one record per notice with the family of notice (creation, collective proceedings, sale, modification, deregistration, accounts), the type of judgment, the company name and registration number (SIREN), the town, the department, the court and the publication date. Good when you can page through an API (100 records per page) and parse the judgment text yourself.

**2. This week's judgments, in the browser, free.** The [French insolvencies this week](https://euroscrape.com/tools/french-insolvencies-this-week) tool lists the liquidations, receiverships and safeguards opened in a department over 7 to 30 days, with a CSV; sole traders are not named. In French: [liquidations de la semaine](https://euroscrape.com/fr/outils/liquidations-semaine). To check a list you already have, the [bulk SIREN check](https://euroscrape.com/tools/bulk-siren-check) reads the register and the BODACC for up to 100 companies.

**3. Filtered export and monitoring, no code.** The [BODACC Scraper](https://apify.com/euroscrape/bodacc-scraper?fpr=53ztcw) Actor on Apify returns one clean row per notice, filtered by family, department, keyword and dates: company, SIREN, town, court, type of judgment, date, link to the notice. Give the run a `monitorName` and schedule it: the next runs return only the notices published since the previous run. To watch your own customers or suppliers rather than a whole department, the [French Companies Scraper](https://apify.com/euroscrape/france-companies?fpr=53ztcw) takes a list of SIREN numbers and flags every company under proceedings (`proceedingsFilter: "only"` keeps them, `"exclude"` removes them from a lead list); the step-by-step is in [Get alerted when a French supplier goes into liquidation](https://euroscrape.com/guides/french-supplier-insolvency-alerts).

## Example exports and what they cost

| Export | Notices | Cost |
|---|---|---|
| Liquidations and receiverships of one department, each week | 10 to 100 | under $0.30 |
| Receiverships only, all France, 30 days | 1,783 | about $5.35 |
| Every liquidation judgment in France, 30 days | 4,716 | about $14.15 |
| 1,000 of your suppliers checked every week (French Companies Scraper) | 1,000 companies | about $4 per run |

Prices: $0.003 per notice and $0.003 per run start for the BODACC Scraper, the first 10 notices of every run free; $4 per 1,000 companies for the French Companies Scraper. No subscription. The counts by department are free on the [department pages](https://euroscrape.com/fr/liquidations/).

## Who does what with it

- **Credit insurers, factors and trade-credit teams** watch their portfolio: a receivership judgment is the signal to stop shipments on credit or to file a claim within the legal deadline.
- **Suppliers and wholesalers** check a new customer before opening an account, and their existing customers every week ([accountants, banks and insurers](https://euroscrape.com/for/accountants-banks-insurers) do the same for their clients).
- **Buyers of liquidation assets** (machines, vehicles, stock) follow the judgments of their sector and region; the notice names the court and the appointed liquidator.
- **Restructuring consultants and lawyers** read the receiverships of their region as they are published.
- **Researchers and journalists** compare departments and months from the free aggregates, and the ratio of liquidations to creations.

## What the gazette does not contain

- **The cause and the amounts.** A notice states the judgment, the court, the company and the appointed professionals; not the debts, the creditors or the headcount.
- **The outcome.** The closing of the proceedings is a later notice, often months or years later; meanwhile the company still shows as "active" in the SIRENE register ([why most French companies in liquidation still look active](https://euroscrape.com/guides/french-company-insolvency-check)).
- **Alsace and Moselle in full.** Under the local regime, the Bas-Rhin, Haut-Rhin and Moselle publish far fewer notices.
- **People.** Sole traders are published under their own name: the free tool masks them, and the Actors return the notice as published, for the legitimate purpose of checking a business partner.

## FAQ

**How many French companies go into liquidation each month?**
4,716 liquidation judgments were published between 31 October 2026 and 29 November 2026, plus 1,783 receiverships; 53,838 liquidations over the 12 complete months to October 2026, about 4,486 a month.

**Which departments have the most liquidations?**
Paris (400 in 30 days), the Gironde (213), the Nord (206), the Seine-Saint-Denis (188) and the Essonne (178). Relative to creations, the Vosges and the Tarn are highest.

**Is a company in liquidation still "active" in the company register?**
Usually yes, for months: the register is updated when the company is struck off, not when the judgment is published. Check the BODACC, not only SIRENE.

**Can I watch only my own customers or suppliers?**
Yes. Give the French Companies Scraper your list of SIREN numbers and a monitor name; each weekly run reports only the companies whose status changed. The BODACC Scraper does the same for a department or a keyword.

**Is it legal to use these notices?**
The BODACC is published precisely so that business partners can know about these judgments; it is open data under the Licence Ouverte 2.0. Mention the source when you republish it, and use notices about sole traders only to check a business relationship.

*Data source: BODACC, Bulletin officiel des annonces civiles et commerciales (DILA), open data, Licence Ouverte 2.0; figures counted on 29 November 2026 for notices published from 31 October 2026 to 29 November 2026, monthly series for November 2025 to October 2026. Not affiliated with the DILA or any court. A French overview by department is at [/fr/liquidations/](https://euroscrape.com/fr/liquidations/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
