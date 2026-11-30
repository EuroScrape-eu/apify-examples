# EuroScrape Apify examples

![EuroScrape Apify examples](.github/social-preview.png)

Small, ready-to-run Python scripts built on [EuroScrape Actors](https://apify.com/euroscrape?fpr=53ztcw) on Apify. Each one runs an Actor, turns its output into something useful and writes a CSV.

| Example | Actor | What it does |
|---|---|---|
| [flight-fare-calendar](flight-fare-calendar/fare_calendar.py) | [Google Flights Scraper](https://apify.com/euroscrape/google-flights-prices?fpr=53ztcw) | Cheapest day to fly on one or more routes, as a calendar |
| [hotel-rate-parity-monitor](hotel-rate-parity-monitor/parity.py) | [Google Hotels Scraper](https://apify.com/euroscrape/google-hotels-prices?fpr=53ztcw) | Is the hotel's own website the cheapest place to book it? |
| [eu-tenders-slack-alerts](eu-tenders-slack-alerts/tenders.py) | [EU Public Tenders Scraper](https://apify.com/euroscrape/eu-public-tenders?fpr=53ztcw) | New public tenders matching your keywords, posted to Slack |
| [french-companies-clay-sheets](french-companies-clay-sheets/README.md) | [French Companies](https://apify.com/euroscrape/france-companies?fpr=53ztcw) | Enrich SIREN numbers from Clay or Google Sheets: directors, revenue, VAT (first 50 companies free) |
| [bodacc-supplier-check](bodacc-supplier-check/README.md) | [BODACC Scraper](https://apify.com/euroscrape/bodacc-scraper?fpr=53ztcw) | Check a list of French suppliers (SIREN) against insolvency notices in the official journal (first 10 notices of each run free) |
| [boamp-tender-digest](boamp-tender-digest/README.md) | [BOAMP Scraper](https://apify.com/euroscrape/boamp-scraper?fpr=53ztcw) | Open French public tenders matching your keywords and departments, sorted by deadline, as a daily CSV (first 10 tenders of each run free) |
| [finess-health-establishments](finess-health-establishments/README.md) | [FINESS Scraper](https://apify.com/euroscrape/finess-scraper?fpr=53ztcw) | French nursing homes, clinics and laboratories by department, with new openings, as a CSV (first 10 establishments of each run free) |
| [recall-watch](recall-watch/README.md) | [RappelConso Scraper](https://apify.com/euroscrape/rappelconso-scraper?fpr=53ztcw) | French consumer product recalls for your brands, keywords or barcodes, as a daily CSV (first 10 recalls of each run free) |
| [rental-yield-france](rental-yield-france/README.md) | [DVF Scraper France](https://apify.com/euroscrape/france-property-prices?fpr=53ztcw) | Gross rental yield of French towns from real DVF sales and the State's rent map, per sale and per town, as a CSV (first 20 sales of every run free) |
| [ev-fast-chargers](ev-fast-chargers/README.md) | [France EV Charging Stations](https://apify.com/euroscrape/irve-charging-stations?fpr=53ztcw) | French EV charging points by department, city, operator, plug and power, as a CSV (first 10 points of each run free) |
| [new-associations-leads](new-associations-leads/README.md) | [French Associations](https://apify.com/euroscrape/french-associations?fpr=53ztcw) | New French associations (Journal officiel) by département, activity or keyword, as a weekly CSV of leads (first 10 notices of each run free) |
| [icpe-inspection-watch](icpe-inspection-watch/README.md) | [France ICPE Installations](https://apify.com/euroscrape/france-icpe-installations?fpr=53ztcw) | French classified industrial sites (Seveso, quarries, wind farms, livestock) by département, with their latest inspection report, as a CSV (first 10 sites of each run free) |
| [classified-hotels-list](classified-hotels-list/README.md) | [France Classified Accommodation](https://apify.com/euroscrape/france-classified-accommodation?fpr=53ztcw) | Every hotel, campsite and holiday residence classified by Atout France in your départements, with stars, capacity and website, as a CSV (first 10 of each run free) |
| [organic-suppliers-france](organic-suppliers-france/README.md) | [France Organic Operators](https://apify.com/euroscrape/france-organic-operators?fpr=53ztcw) | Certified organic producers, processors and wholesalers in France (Agence Bio) by product, activity and département, or a check of your suppliers' SIRET, as a CSV (first 10 of each run free) |
| [food-hygiene-leads](food-hygiene-leads/README.md) | [France Food Hygiene Inspections](https://apify.com/euroscrape/france-food-hygiene?fpr=53ztcw) | Official French food hygiene inspection results (Alim'confiance) for your départements or towns as a CSV, with weekly alerts on new "to be improved" and "urgent" ratings. |
| [french-schools-list](french-schools-list/README.md) | [France Schools Directory](https://apify.com/euroscrape/france-schools-directory?fpr=53ztcw) | French schools, collèges and lycées from the official education directory (address, phone, e-mail, website, features) as a CSV, with monthly change alerts. |
| [shop-complaint-rate](shop-complaint-rate/complaints.py) | [Trusted Shops Scraper](https://apify.com/euroscrape/trusted-shops-scraper?fpr=53ztcw) | Online shops of a niche ranked by their share of unhappy customers |

## Run one

```bash
pip install apify-client requests
export APIFY_TOKEN=your_token   # https://console.apify.com/settings/integrations
python flight-fare-calendar/fare_calendar.py LIS-AMS MAD-ROM --days 30 --nonstop
```

Usage for each script is in its docstring. Runs are billed to your own Apify account.

More: [euroscrape.com](https://euroscrape.com/) · [all Actors](https://apify.com/euroscrape?fpr=53ztcw) · [MCP server for AI agents](https://github.com/EuroScrape-eu/euroscrape-mcp)

## License

MIT

## Comparison guides

Honest comparisons of the tools for a few common jobs, with prices and public success rates read on the Apify Store (EuroScrape included, and said so when it is not the best fit):

- [Best Vinted Scraper 2026: 5 Options Compared](guides/best-vinted-scraper.md)
- [Best Kleinanzeigen Scraper 2026: 5 Options Compared](guides/best-kleinanzeigen-scraper.md)
- [Best Tool to Find Local Businesses Without a Website (2026)](guides/best-tool-businesses-without-website.md)
- [Best French Company Data API 2026 (SIRENE, NAF Code)](guides/best-french-company-data-api.md)
- [Alternative à l'API Pappers : liste d'entreprises par code NAF](guides/alternative-api-pappers.md)
- [New Businesses Without a Website: the First Web-Design Lead](guides/new-businesses-without-website.md) (measured every Monday: about 5,900 new UK companies, 3,200 in New York, Colorado and Connecticut and 1,100 in France register each week with no domain name at their name)
- [A Google Sheet of New Businesses Without a Website, Every Monday](guides/google-sheets-new-businesses-without-website.md) (Apps Script, opening line per company)


## Data guides: French open data for B2B lists

One guide per official French register: how many there are, by department, the free sources, and what the data does not contain. Figures dated and recounted weekly on euroscrape.com. The same registers, read by profession (web agencies, renovation installers, construction suppliers, SaaS vendors, accountants and banks, public-procurement bidders, hospitality, property investors, food suppliers): [euroscrape.com/for/](https://euroscrape.com/for/).

- [French Hotels Database: Classified Hotels & Campsites](guides/french-hotels-database-classified.md)
- [French Schools Database: Every School, Collège and Lycée](guides/french-schools-database-directory.md)
- [RGE Contractors List: French Energy-Renovation Companies](guides/french-rge-contractors-list.md)
- [French Hygiene Inspections Data: Restaurants and Food Shops](guides/french-restaurant-hygiene-inspections-data.md)
- [French Organic Operators List: Farms, Processors, Shops](guides/french-organic-operators-list.md)
- [French Energy Ratings Data: DPE by Department, F and G](guides/french-energy-ratings-dpe-data.md)
- [French Public Tenders Data: BOAMP Notices by Department](guides/french-public-tenders-boamp-data.md)
- [New French Associations Data: JOAFE Notices by Department](guides/french-associations-registry-data.md)
- [French Property Prices Data: DVF Sold Prices by City](guides/french-property-prices-dvf-data.md)
- [French Company Liquidations Data: BODACC by Department](guides/french-company-liquidations-data.md)

## Weekly counts: new companies without a website

Recounted every Monday from the official registers and the public DNS, with the rules of the No-Website Leads Actor (holding and property companies set aside, no company name kept), each with a JSON copy:

- [New UK companies without a website, week by week](https://euroscrape.com/data/uk-new-companies-without-website) (Companies House, share by SIC activity)
- [New US companies without a website, week by week](https://euroscrape.com/data/us-new-companies-without-website) (New York, Colorado, Connecticut)
- [New French companies without a website, week by week](https://euroscrape.com/data/france-new-companies-without-website) (BODACC, share by activity)
- [Three countries side by side, and what the share means](https://euroscrape.com/articles/28-new-companies-without-website-weekly)
- The series as a CSV: [Kaggle](https://www.kaggle.com/datasets/euroscrape/new-companies-without-website-weekly) · [Hugging Face](https://huggingface.co/datasets/EuroScrape/new-companies-without-website-weekly)

## Free open datasets

Counts built from official registers, as CSV, each with a notebook (no personal data). All of them: [Hugging Face collection](https://huggingface.co/collections/EuroScrape/company-and-market-signals-europe-and-us-6afc8ee1691da3dc0d5f00b0) · [Kaggle](https://www.kaggle.com/euroscrape/datasets).

- [US startup raises by state (SEC Form D, 30 days)](https://huggingface.co/datasets/EuroScrape/us-startup-funding-by-state-2026-11) · [notebook](https://www.kaggle.com/code/euroscrape/where-us-startups-raised-money-this-month)
- [US new business filings per month (New York, Colorado, Connecticut)](https://huggingface.co/datasets/EuroScrape/us-new-business-filings-monthly-2024-2026) · [notebook](https://www.kaggle.com/code/euroscrape/us-new-business-filings-month-by-month)
- [US building permits in six cities by type (30 days)](https://huggingface.co/datasets/EuroScrape/us-building-permits-six-cities-2026-11)
- [French housing building permits granted to companies, by department (Sitadel, May to October 2026)](https://huggingface.co/datasets/EuroScrape/france-building-permits-by-department-2026-11) · [Kaggle](https://www.kaggle.com/datasets/euroscrape/france-building-permits-by-department-2026-11)
- [French company liquidations per 100 creations, by department (BODACC, 30 days and 12 months)](https://huggingface.co/datasets/EuroScrape/france-liquidation-rates-by-department-2026-11) · [Kaggle](https://www.kaggle.com/datasets/euroscrape/france-liquidation-rates-by-department-2026-11)

Notebooks on Kaggle for the French registers by department (each computes its figures from the published file): [schools](https://www.kaggle.com/code/euroscrape/french-schools-by-department-official-directory) · [classified hotels and campsites](https://www.kaggle.com/code/euroscrape/classified-hotels-and-campsites-in-france) · [RGE contractors](https://www.kaggle.com/code/euroscrape/rge-renovation-contractors-by-french-department) · [food hygiene inspections](https://www.kaggle.com/code/euroscrape/food-hygiene-inspections-by-french-department) · [energy ratings (DPE)](https://www.kaggle.com/code/euroscrape/energy-ratings-of-french-homes-by-department) · [public tenders](https://www.kaggle.com/code/euroscrape/french-public-tenders-by-department-30-days) · [new associations](https://www.kaggle.com/code/euroscrape/new-french-associations-by-department) · [organic operators](https://www.kaggle.com/code/euroscrape/organic-operators-by-french-department) · [housing permits](https://www.kaggle.com/code/euroscrape/housing-permits-to-companies-by-department).
- [French company signals by département and day (creations, insolvencies, contract awards)](https://huggingface.co/datasets/EuroScrape/france-company-signals-daily-2026-11) · [notebook](https://www.kaggle.com/code/euroscrape/french-companies-start-fail-and-win-contracts)

<sub>Links to apify.com carry EuroScrape's Apify affiliate code: if you take a paid Apify plan, Apify may pay EuroScrape a commission, at no cost to you.</sub>
