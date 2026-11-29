# French schools database: every school, collège and lycée, with contacts and options

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-schools-database-directory](https://euroscrape.com/guides/french-schools-database-directory)*

Textbook and edtech publishers, school catering companies, furniture and equipment suppliers, tutoring and language-stay providers, school photographers and relocation services all need the same list: the French schools of a territory, by level and status, with a working address and an institutional contact. The Ministry of National Education publishes that directory as open data. This guide gives the counts, the three ways to get the list and what it does not contain.

## How many there are (official directory, 28 November 2026)

Open establishments counted by department from the annuaire de l'éducation (data.education.gouv.fr), read on 28 November 2026:

| Level | Establishments |
|---|---|
| Primary schools (écoles) | 48,328 |
| Middle schools (collèges) | 9,178 |
| High schools (lycées) | 5,647 |
| EREA (adapted education) | 80 |
| **All levels** | **63,233** |

52,892 are public and 10,335 private (under contract with the State); 7,664 belong to a priority education network (REP or REP+). 63,021 have an institutional e-mail address and 10,918 a website.

Options declared in the directory:

| Option | Establishments |
|---|---|
| School canteen | 59,035 |
| Nursery classes (maternelle) | 35,241 |
| ULIS inclusion unit | 10,435 |
| Boarding (internat) | 4,299 |
| Apprenticeship section | 2,589 |
| European section | 2,430 |
| SEGPA adapted section | 1,552 |
| International section | 328 |

The five departments with the most establishments:

| Department | Establishments | Collèges | Lycées | Private |
|---|---|---|---|---|
| [Nord (59)](https://euroscrape.com/fr/ecoles/nord-59) | 2,334 | 372 | 185 | 426 |
| [Bouches-du-Rhône (13)](https://euroscrape.com/fr/ecoles/bouches-du-rhone-13) | 1,654 | 242 | 172 | 292 |
| [Pas-de-Calais (62)](https://euroscrape.com/fr/ecoles/pas-de-calais-62) | 1,555 | 214 | 89 | 157 |
| [Rhône (69)](https://euroscrape.com/fr/ecoles/rhone-69) | 1,427 | 234 | 163 | 352 |
| [Seine-et-Marne (77)](https://euroscrape.com/fr/ecoles/seine-et-marne-77) | 1,403 | 192 | 106 | 101 |

Paris has the most lycées (243), ahead of the Nord (185) and the Bouches-du-Rhône (172). The Nord also has the most boarding schools (133), then the Gironde (114) and the Pyrénées-Atlantiques (104). Private education weighs most in the west: 47.9 % of establishments in the Morbihan and 44.4 % in the Vendée. Every department is on the [French pages by department](https://euroscrape.com/fr/ecoles/) and, in English with a JSON copy, on the [data page](https://euroscrape.com/data/france-schools-by-department).

## Three ways to get the list

**1. The official directory, free.** The Ministry publishes the annuaire de l'éducation on [data.education.gouv.fr](https://data.education.gouv.fr/explore/assets/fr-en-annuaire-education/) and [data.gouv.fr](https://www.data.gouv.fr/fr/datasets/5889d03fa3a72974cbf0d5b1) under the Licence Ouverte 2.0, as a CSV or JSON export of the whole directory and an API paged by 100 rows. One row per school site with its UAI code, name, level, public or private status, address, postcode, town, phone, institutional e-mail, website, SIRET, academy, GPS coordinates and options. Good when you want everything and can filter a 63,000-line file yourself.

**2. One town, in the browser, free.** The [French schools list tool](https://euroscrape.com/tools/french-schools-list) shows the schools, collèges and lycées of a town with address, phone, e-mail and website, and gives a CSV. Nothing to install; the page reads the public API directly. In French: [écoles, collèges et lycées d'une commune](https://euroscrape.com/fr/outils/ecoles-colleges-lycees).

**3. Filtered export and monitoring, no code.** The [France Schools Directory](https://apify.com/euroscrape/france-schools-directory?fpr=53ztcw) Actor on Apify filters the directory by town, department or region, academy, level, public or private status and options (boarding, canteen, international or European section, ULIS, SEGPA, apprenticeship), and returns one clean row per school: UAI code, name, level, status, address, postcode, town, phone, institutional e-mail, website, SIRET, academy, GPS position and options. Give the run a `monitorName` and schedule it: the next runs return only new or changed schools, with an optional alert on Telegram, Slack, Discord or a webhook. Head teacher names are never returned, and e-mail addresses that look personal are removed.

## Example exports and what they cost

| Export | Schools | Cost |
|---|---|---|
| Every lycée in France | 5,647 | about $16.94 |
| Every collège in France | 9,178 | about $27.53 |
| All private schools, collèges and lycées | 10,335 | about $31.01 |
| Every establishment of the Nord (59) | 2,334 | about $7.00 |
| Boarding schools of one region | a few hundred | about $1 |

Prices: $0.003 per school and $0.003 per run start; the first 10 schools of every run are free. No subscription. The counts by department are free on the [department pages](https://euroscrape.com/fr/ecoles/).

## What the directory does not contain

- **Universities and higher education.** The directory stops at the lycée; higher education establishments are in other datasets of the Ministry of Higher Education.
- **People.** No head teacher, teacher or staff name; the e-mail is the school's institutional mailbox. The Actor removes addresses that look personal.
- **Pupil lists or results.** Enrolment figures and exam results are published in separate datasets; the directory describes the establishment, not its pupils.
- **Companies behind private schools.** The SIRET is in the directory; for the legal entity, its directors and accounts, use the [French Companies](https://apify.com/euroscrape/france-companies?fpr=53ztcw) Actor by SIREN or by activity code 85.

## FAQ

**Is every French school in the directory?**
Yes for public and private schools under contract that are open: 63,233 primary schools, collèges, lycées and EREA on 28 November 2026. Schools that closed are flagged and excluded from the counts here.

**Does it give a direct contact for each school?**
It gives the institutional phone number and e-mail of the establishment (63,021 of the 63,233 have an e-mail) and the website when there is one (10,918). It never names the head teacher or any staff member.

**How do I get only private schools, or only schools with boarding?**
Filter on the status and the options: the directory flags boarding, canteen, ULIS, SEGPA, apprenticeship, European and international sections. Nationally, 10,335 establishments are private and 4,299 offer boarding.

**Can I be told when a school opens or changes its contacts?**
Yes. A scheduled Actor run with a monitor name compares each run with the previous ones and delivers only new or changed schools, optionally with an alert on Telegram, Slack, Discord or a webhook.

**Is it legal to use for marketing to schools?**
The directory is open data under the Licence Ouverte 2.0 and describes establishments, not people: institutional address, phone and mailbox. Mention the source when you republish it, and follow the rules on commercial e-mail to organisations.

*Data source: annuaire de l'éducation, Ministry of National Education, data.education.gouv.fr, Licence Ouverte 2.0; figures read on 28 November 2026. Not affiliated with the Ministry. A French overview by department is at [/fr/ecoles/](https://euroscrape.com/fr/ecoles/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
