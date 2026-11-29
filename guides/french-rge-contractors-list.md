# RGE contractors list: every French energy-renovation company certified by trade and department

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-rge-contractors-list](https://euroscrape.com/guides/french-rge-contractors-list)*

Heat-pump and boiler manufacturers, solar and insulation distributors, building-material wholesalers, insurers, energy suppliers running CEE schemes, lead marketplaces and software vendors for tradespeople all prospect the same companies: the French contractors who hold the RGE label (Reconnu Garant de l'Environnement). RGE is the certification a contractor needs for its customers to receive state renovation aid (MaPrimeRénov', CEE bonuses, eco-PTZ loans), so the list is the map of the companies that actually do subsidised energy renovation. The ADEME publishes it as open data. This guide gives the counts, the three ways to get the list and what it does not contain.

## How many there are (official ADEME list, 28 November 2026)

Companies (one SIRET each) holding at least one valid RGE qualification, counted by the department of their postcode on 28 November 2026: **58,632 companies** and **155,857 qualifications**, so 2.7 qualifications per company on average.

Companies qualified in each family of works (a company counts once per family):

| Family of works | RGE companies |
|---|---|
| Heat pumps (heating, thermodynamic water heaters) | 15,698 |
| Insulation (walls, lofts, roofs) | 13,173 |
| Windows, shutters, doors | 12,910 |
| Mechanical ventilation | 6,042 |
| Wood heating (stoves, inserts, boilers) | 5,874 |
| Solar (photovoltaic, thermal) | 5,690 |
| Gas boilers | 4,760 |
| Energy studies and engineering | 4,517 |
| Energy audits | 3,825 |

The five departments with the most RGE companies:

| Department | RGE companies | Qualifications | Heat pumps | Insulation | Solar |
|---|---|---|---|---|---|
| [Rhône (69)](https://euroscrape.com/fr/rge/rhone-69) | 1,868 | 4,435 | 417 | 313 | 215 |
| [Nord (59)](https://euroscrape.com/fr/rge/nord-59) | 1,649 | 5,570 | 385 | 526 | 86 |
| [Isère (38)](https://euroscrape.com/fr/rge/isere-38) | 1,512 | 3,750 | 398 | 303 | 149 |
| [Gironde (33)](https://euroscrape.com/fr/rge/gironde-33) | 1,436 | 3,284 | 374 | 195 | 206 |
| [Loire-Atlantique (44)](https://euroscrape.com/fr/rge/loire-atlantique-44) | 1,414 | 3,901 | 327 | 311 | 96 |

The trades are not spread evenly. Heat-pump installers are densest in the Rhône (417), the Isère (398) and the Haute-Garonne (387); solar installers in the Rhône (215), the Hérault (214) and the Haute-Garonne (207); insulation companies in the Nord (526), the Pas-de-Calais (423) and the Bas-Rhin (339). Every department, with its trades and most frequent qualifications, is on the [French pages by department](https://euroscrape.com/fr/rge/) and, in English with a JSON copy, on the [data page](https://euroscrape.com/data/france-rge-companies-by-department).

## Three ways to get the list

**1. The official list, free.** The ADEME publishes the list of RGE companies on data.ademe.fr and [data.gouv.fr](https://www.data.gouv.fr/fr/datasets/62bd63b70ff1edf452b83a6b) under the Licence Ouverte 2.0: one line per qualification (not per company), with the company name, SIRET, address, postcode, town, phone, e-mail, website, the work domain, the certifying body (Qualibat, Qualit'EnR, Qualifelec, OPQIBI and others), the certificate number and its validity dates. Good when you can merge 155,000 lines into one row per company yourself and refresh the file regularly, since qualifications expire.

**2. One town, in the browser, free.** The [RGE contractors tool](https://euroscrape.com/tools/rge-certified-contractors-france) lists the RGE companies of a French town with their qualifications, certifier, validity dates and certificate, and gives a CSV. Nothing to install; the page reads the public API directly. In French: [artisans RGE d'une commune](https://euroscrape.com/fr/outils/artisans-rge).

**3. Filtered export and monitoring, no code.** The [France RGE & Qualiopi Scraper](https://apify.com/euroscrape/france-certified-companies?fpr=53ztcw) Actor on Apify filters the list by department, postcode, work domain (twelve domains from heat pumps to roof windows), category of works, certifying body, companies working for individuals, certification date (`certifiedSince`) and expiry date (`expiringBefore`), and returns one row per company: name, SIRET, address, phone, e-mail, website, domains, every qualification with its body, dates and certificate link, first certification date and next expiry. An option adds the official company profile from the company register (legal form, NAF code, creation date, headcount, latest revenue, VAT number, directors). Give the run a `monitorName` and schedule it: the next runs return only newly certified companies, with an optional alert on Telegram, Slack, Discord or a webhook.

## Example exports and what they cost

| Export | Companies | Cost |
|---|---|---|
| Every heat-pump installer in France | 15,698 | about $47.09 |
| Every solar installer in France | 5,690 | about $17.07 |
| All RGE companies of the Rhône (69) | 1,868 | about $5.60 |
| Insulation companies of the Nord (59) | 526 | about $1.58 |
| The same 526 with the official company profile | 526 | about $2.63 |

Prices: $0.003 per RGE company and $0.003 per run start, plus $0.002 per company when the company profile option is on. No subscription. The counts by department and trade are free on the [department pages](https://euroscrape.com/fr/rge/).

## Why the dates matter

A qualification is valid for a fixed period and must be renewed; a company whose last qualification lapses leaves the list. Two dates make the list a prospecting calendar. `certifiedSince` finds the companies that just obtained a qualification, typically a contractor entering the heat-pump or solar market who needs equipment, training, insurance and leads. `expiringBefore` finds the companies whose certificate ends in the coming months, the moment certifying bodies, trainers and insurers are consulted again.

## What the list does not contain

- **Contractors without the RGE label.** Most French building companies are not RGE, and only RGE work gives access to state aid. For every building company of an area, certified or not, export the company register by activity code (43 for building trades) with the [French Companies](https://apify.com/euroscrape/france-companies?fpr=53ztcw) Actor.
- **Reviews, prices or quotes.** The list says who is certified for what, not how good or how expensive they are.
- **Expired qualifications**, unless you ask for them (`includeExpired`): the default export keeps companies with a valid qualification.
- **People, by default.** The official list gives company contacts: the business phone, e-mail and website. Directors appear only with the company profile option, from the company register; they are personal data to use under the GDPR (legitimate interest, opt-out).

## FAQ

**What does RGE mean and why does it matter for sales?**
RGE (Reconnu Garant de l'Environnement) is the state-recognised label a contractor must hold for its customers to receive MaPrimeRénov', CEE bonuses or an eco-PTZ loan. The 58,632 RGE companies counted on 28 November 2026 are therefore the companies that sell and install subsidised energy renovation in France.

**How many RGE heat-pump installers are there in France?**
15,698 companies held a valid heat-pump qualification on 28 November 2026, the largest family ahead of insulation (13,173) and windows (12,910). The Rhône (417), the Isère (398) and the Haute-Garonne (387) have the most.

**Does the list include phone numbers and e-mails?**
Yes. The official ADEME list carries the business phone, e-mail and website declared at certification, and the certificate itself for each qualification. It names no person; directors come only from the company register, as an option.

**Can I receive only newly certified companies every week?**
Yes. Schedule the Actor with a monitor name: each run compares with the previous ones and delivers only companies not delivered before, with an alert on Telegram, Slack, Discord or a webhook if you want one.

**Is it legal to use for B2B prospecting?**
The list is open data under the Licence Ouverte 2.0 and describes companies, with the professional contacts they declared to the certifying bodies. Mention the source when you republish it; director names, when you add them, fall under the GDPR.

*Data source: ADEME, list of RGE-certified companies, data.ademe.fr and data.gouv.fr, Licence Ouverte 2.0; figures read on 28 November 2026. Not affiliated with the ADEME or any certifying body. A French overview by department is at [/fr/rge/](https://euroscrape.com/fr/rge/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
