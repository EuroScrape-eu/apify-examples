---
lang: en
title: New Businesses Without a Website: Daily Lead List
description: >-
  List newly registered companies that have no website yet, from official registers (UK, France, US states). Pay per lead from $0.005, free skipped results.
---
# New businesses without a website: how to get a fresh list from the official registers

A company registered this week has no website, no agency and often no accountant yet. That makes it the best moment to contact it if you sell web design, domains, hosting, accounting or insurance. The problem is that most "businesses without a website" lists are built from Google Maps, so they show businesses that have been open for years and that every agency has already called.

The fresher source is the company registers themselves. Every new company is published there, with its name, legal form, activity and registered office. What is missing is the one thing you need: does it already have a website? That is what the [No-Website Leads actor](https://apify.com/euroscrape/no-website-leads) adds. It reads the new registrations, tests the domain names that can be built from each company name, reads the page that answers, and keeps only the companies with no site.

## Where the data comes from

- **United Kingdom**: Companies House, the official register.
- **France**: the BODACC, the official gazette where every new company is published. The notice often gives the day the activity starts, sometimes weeks ahead.
- **United States**: open data of the Secretaries of State of New York, Pennsylvania, Colorado, Connecticut and Oregon, the Texas Comptroller, and new business licenses in Los Angeles, San Francisco, Chicago and Seattle.

Each lead links to its official record. Only companies are covered: no sole traders, no director names, no personal phone numbers.

## Free options, and their limits

The registers are public and free. Companies House has a search page and a free API, and the French annuaire-entreprises.data.gouv.fr lets you look up any company. You can browse them by hand, but you would need to check each name for a website yourself, one by one. Lists from Google Maps tools are free or cheap, but they show established businesses. The actor does the domain check for you and filters by trade and place (restaurants in Manchester, contractors in Denver).

To see it on this week's French registrations before spending anything, the free [new French companies without a website](https://euroscrape.com/tools/new-french-companies-without-website) tool checks the domain names of up to 150 new companies of a département in your browser (in French: [nouvelles sociétés sans site](https://euroscrape.com/fr/outils/nouvelles-entreprises-sans-site)). On 30 November 2026, for the Rhône over the last 7 days, 36 of the 83 new companies it checked had no domain name at their name. For the United States, the free [new US companies this week](https://euroscrape.com/tools/us-new-companies-this-week) tool checks the .com and .net names of the 150 most recent filings of New York, Colorado, Connecticut, Texas or Oregon: the same day, 83 of 150 in New York and 73 of 150 in Colorado had none.

## A real example

From a sample run on 4 October 2026: TAP WAGON LTD, a UK private limited company registered on 2 October 2026 (event catering, public houses and bars). Three domains at its name were registered, one of them created on 28 September 2026, days before the company, and no page answers there yet. That is the warm signal the actor flags with `domainRecent: true`: someone is about to need a website.

```json
{
  "type": "lead",
  "country": "UK",
  "name": "TAP WAGON LTD",
  "legalForm": "Private limited company",
  "registeredOn": "2026-10-02",
  "activity": "Event catering activities; Public houses and bars; Other amusement and recreation activities n.e.c.",
  "websiteStatus": "domain_registered",
  "domain": "tapwagon.co.uk",
  "domainCreatedOn": "2026-09-28",
  "domainRecent": true,
  "domainPage": "no_response",
  "ageDays": 2,
  "scrapedAt": "2026-10-04T04:31:59.945Z"
}
```

In that run (160 companies registered between 28 September and 2 October 2026, holding and property companies set aside), 90 had no domain at their name and 28 had a domain with no site on it. Counts change with every run. More in the [full sample output](https://euroscrape.com/examples/no-website-leads).

<!-- etude:debut -->
## How many, this week: France, measured on 30 November 2026

We ran the same check as the Actor on the companies registered in France over the last 7 days (2026-11-23 to 2026-11-30, BODACC open data):

| Step | Count |
|---|---|
| Creation notices published | 12,970 |
| Sole traders (people, set aside) | 8,010 |
| Companies | 4,960 |
| Property-holding companies, holdings and registrations with no activity yet (set aside) | 2,590 |
| Companies that may need a website | 2,370 |
| Random sample checked in the DNS | 1,500 |
| **No domain name at their name** | **698 (46.5 %)** |

So about **1,103 new French companies a week** register without a domain name at their name. An active domain at the same name may belong to an older namesake, which only reading the page tells apart (the Actor does, the quick check does not), and a company may run its site under another name: the count is an estimate. By activity, from the words of the declared purpose, the share without a domain: restaurants and food 49.7 % (79 of 159), construction trades 47.1 % (124 of 263), retail and trade 45.0 % (130 of 289), consulting 32.8 % (96 of 293), IT 29.7 % (30 of 101). Method: domains .fr and .com built from the company name, joined or hyphenated, checked through public DNS over HTTPS; script `etude_nouvelles_sans_site.py`, no company name kept in the results. Recounted every Monday: [week by week](https://euroscrape.com/data/france-new-companies-without-website).
<!-- etude:fin -->

<!-- etude-us:debut -->
## How many, this week: United States, measured on November 30, 2026

The same check on the companies filed in New York, Colorado and Connecticut over the last 7 days (state open data, holdings, property companies and condo associations set aside): 61.2% in New York (245 of 400), 53.0% in Colorado (212 of 400) and 49.5% in Connecticut (198 of 400) had no .com or .net domain at their name. That is about **3,190 new companies a week** in these 3 states alone. Recounted every Monday: [week by week](https://euroscrape.com/data/us-new-companies-without-website).
<!-- etude-us:fin -->

<!-- etude-uk:debut -->
## How many, this week: United Kingdom, measured on 30 November 2026

The same check on the 14,718 active companies incorporated at Companies House from 23 November 2026 to 29 November 2026 (516 checked from a random sample of 600, holding, property and dormant companies set aside by SIC code): 46.9% had no .co.uk, .com or .uk domain at their name, about **5,936 new UK companies a week**. Recounted every Monday: [week by week](https://euroscrape.com/data/uk-new-companies-without-website).
<!-- etude-uk:fin -->

## How to use it in three steps

1. **Choose countries and a period**: for example the US state of New York, registered in the last 7 days. Texas and Oregon publish with a delay of a few days, so go back three weeks or more.
2. **Filter** by activity keywords, UK towns and postcodes, French departments or US cities, and choose the output: `noWebsite`, `noDomain`, `newDomain` or `all`.
3. **Schedule it daily** with a monitor name: each run returns only the companies you have not received yet, with optional alerts to Telegram, Discord, Slack or a webhook.

```json
{ "countries": ["US"], "usStates": ["NY"], "registeredInLastDays": 7, "maxItems": 100 }
```

For established local businesses rather than new companies, see our guide to [businesses without a website from Google Maps](https://euroscrape.com/guides/businesses-without-website-list). AI agents can call it through the [Apify MCP server](https://euroscrape.com/guides/euroscrape-mcp-claude-chatgpt-cursor).

## Pricing

Pay per result, no subscription: $0.003 per run, $0.005 per no-website lead, $0.002 per company when you ask for every new company. Companies that already have a website, or that are skipped, cost nothing in the default mode. Prices read from the actor's pricing file on 8 November 2026.

## FAQ

**Is there a list of all new LLCs?** Each US state publishes its own filings, in different formats and with different delays. The actor puts the covered ones in one format.

**How do you decide that a company has no website?** It tests the domain names built from the company name and reads the page. When a live site on a much older domain might belong to another business with the same name, the company is set aside as unsure and is not sold as a lead.

**Does it include owner names or personal phones?** No. It returns the public record of a legal entity only.

**Can I contact the leads?** The data is public, but how you contact people is regulated (GDPR, CAN-SPAM, PECR). You are responsible for your outreach.

[Open No-Website Leads on Apify](https://apify.com/euroscrape/no-website-leads)

See also: [new US company filings by state](secretary-of-state-new-business-filings.md). Every Monday in a spreadsheet, with an opening line for each company: [Google Sheets script for new businesses without a website](google-sheets-new-businesses-without-website.md).

Comparison: [best tool to find businesses without a website](https://euroscrape.com/guides/best-tool-businesses-without-website). For established local businesses: [how many have no website, city by city](https://euroscrape.com/tools/businesses-without-website), free.
