# French energy ratings data (DPE): every home's label, the F and G "thermal sieves", by department

*Canonical version, kept up to date: [https://euroscrape.com/guides/french-energy-ratings-dpe-data](https://euroscrape.com/guides/french-energy-ratings-dpe-data)*

Insulation and heat-pump installers, energy-renovation brokers, estate agencies, landlords and property investors, lenders and local authorities all work from the same public record: the energy performance certificate (DPE) that every French home must hold when it is sold or rented. The ADEME publishes every certificate issued since July 2021 as open data, with the address, the energy and climate labels, the floor area and the heating system. Since 1 January 2025 a home rated G can no longer be put on the rental market; F follows in 2028 and E in 2034. This guide gives the counts, the three ways to get the certificates and what the data does not contain.

## How many there are (ADEME database, 28 November 2026)

Certificates of existing homes present in the ADEME base on 28 November 2026, counted by department of the normalised address: **16,091,409 certificates**, of which **1,570,888 rated F or G** (9.8 %). A home sold or rented several times can hold several certificates.

| Energy label | Certificates | Share |
|---|---|---|
| A | 246,730 | 1.5 % |
| B | 810,800 | 5.0 % |
| C | 5,913,446 | 36.7 % |
| D | 4,996,926 | 31.1 % |
| E | 2,552,619 | 15.9 % |
| F | 1,003,056 | 6.2 % |
| G | 567,832 | 3.5 % |

By property type: 10,401,209 flats, 4,719,365 houses and 399,893 whole buildings. 2,171,709 certificates were issued in 2026 so far, against 2,953,238 in 2025.

The departments where F and G weigh most (at least 20,000 certificates):

| Department | Certificates | Share F+G |
|---|---|---|
| [Creuse (23)](https://euroscrape.com/fr/passoires-thermiques/creuse-23) | 23,222 | 32.8 % |
| [Cantal (15)](https://euroscrape.com/fr/passoires-thermiques/cantal-15) | 25,028 | 29.5 % |
| Hautes-Alpes (05) | 42,805 | 23.4 % |
| Corrèze (19) | 45,289 | 21.2 % |
| Nièvre (58) | 45,663 | 20.9 % |

At the other end, the Hérault (2.6 %), the Aude (2.9 %), the Bouches-du-Rhône (3.2 %), the Gard (3.4 %) and the Var (3.5 %) have the fewest thermal sieves: rural, cold, old housing against recent Mediterranean housing. In volume, [Paris (75)](https://euroscrape.com/fr/passoires-thermiques/paris-75) has both the most certificates (869,129) and the most F and G homes (158,885, 18.3 %), ahead of the [Nord (59)](https://euroscrape.com/fr/passoires-thermiques/nord-59) (615,841 certificates, 55,256 F or G), the Rhône (522,456), the Hauts-de-Seine (506,005, of which 64,008 F or G) and the [Bouches-du-Rhône (13)](https://euroscrape.com/fr/passoires-thermiques/bouches-du-rhone-13) (494,164). Every department, with its energy and climate labels, houses and flats and the towns with the most F and G homes, is on the [French pages by department](https://euroscrape.com/fr/passoires-thermiques/) and, in English with a JSON copy, on the [data page](https://euroscrape.com/data/france-energy-ratings-by-department).

## Three ways to get the certificates

**1. The official database, free.** The ADEME publishes the certificates of existing homes on [data.ademe.fr](https://data.ademe.fr/datasets/dpe03existant) under the Licence Ouverte 2.0, with a download and an API: one line per certificate with the address, postcode, town, floor area, year of construction, energy and climate labels, consumption and emissions, heating and hot-water systems, issue date and certificate number. Good when you can page through an API of 16 million lines and normalise addresses yourself.

**2. One address, in the browser, free.** The [energy rating check](https://euroscrape.com/fr/outils/dpe-adresse) finds the certificates of a French address and says whether the home can still be rented under the current rules. Nothing to install; the page reads the public API directly (in French).

**3. Filtered export and monitoring, no code.** The [France Energy Performance Certificates](https://apify.com/euroscrape/france-energy-ratings?fpr=53ztcw) Actor on Apify returns the certificates of a town, a postcode or a radius around an address, filtered by label (for example F and G only), property type, floor area and issue date, one clean row per certificate: address, floor area, energy and climate labels, consumption, heating system, date and certificate number. Give the run a `monitorName` and schedule it: the next runs return only the certificates issued since the previous run, which is how an installer receives every newly diagnosed F or G home of its area each week.

## Example exports and what they cost

| Export | Certificates | Cost |
|---|---|---|
| All F and G homes within 2 km of an address | 500 to 3,000 | $0.50 to $3 |
| All F and G homes of the Creuse (23) | about 7,600 | about $7.60 |
| New certificates of one town, each week | a few dozen | a few cents |
| All F and G homes of Paris | 158,885 | about $158.89 |

Prices: $0.001 per certificate and $0.003 per run start. No subscription. The counts by department are free on the [department pages](https://euroscrape.com/fr/passoires-thermiques/).

## Who does what with it

- **Renovation companies** (insulation, heat pumps, windows: the [RGE-certified contractors](https://euroscrape.com/guides/french-rge-contractors-list) that state aid requires) build lists of F and G homes by town and watch the new certificates: a home diagnosed F or G is a renovation project within months, especially if it is rented.
- **Estate agencies, landlords and property managers** check the label of a home before a sale or a lease and the rental calendar (G banned since 2025, F in 2028, E in 2034).
- **Lenders and insurers** read the energy risk of a portfolio by department and town.
- **Local authorities and researchers** compare the share of thermal sieves between departments and towns from the free aggregates.

## What the data does not contain

- **Owners and tenants.** A certificate describes a home: address, surface, labels, systems. No person is named anywhere in the base, the Actor or the tool.
- **Homes never sold, rented or renovated since July 2021.** Only homes that needed a certificate are in the base, not the whole housing stock; counts are certificates, not homes.
- **Certificates issued before July 2021.** The older method is a separate dataset and its labels are not comparable.
- **New buildings.** Certificates of new homes are published in another ADEME dataset.

## FAQ

**How many homes in France are rated F or G?**
1,570,888 certificates of existing homes carried an F or G label on 28 November 2026, 9.8 % of the 16,091,409 certificates issued since July 2021. Because a home can hold several certificates, the number of distinct homes is somewhat lower.

**Which departments have the most thermal sieves?**
In share, the Creuse (32.8 %), the Cantal (29.5 %) and the Hautes-Alpes (23.4 %); in volume, Paris (158,885 F and G certificates), the Hauts-de-Seine (64,008) and the Nord (55,256).

**Can I get the F and G homes around an address?**
Yes. The Actor takes an address and a radius in metres and returns the certificates within it, filtered by label; the department pages give the towns with the most F and G homes to start from.

**Is the address of a home personal data?**
The ADEME publishes the address with each certificate because the certificate attaches to the dwelling, not to a person. No name is attached. Use the data for the dwelling itself (renovation offers, portfolio analysis) and keep to the open-data licence.

**Can a G-rated home still be rented?**
Not since 1 January 2025 for a new lease; F-rated homes follow on 1 January 2028 and E-rated homes in 2034. The free check gives the answer for one address.

*Data source: ADEME, energy performance certificates of existing homes since 1 July 2021 (dpe03existant), data.ademe.fr, Licence Ouverte 2.0; figures read on 28 November 2026. Not affiliated with the ADEME. A French overview by department is at [/fr/passoires-thermiques/](https://euroscrape.com/fr/passoires-thermiques/).*

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
