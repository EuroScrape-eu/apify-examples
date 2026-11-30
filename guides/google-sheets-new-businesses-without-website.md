---
lang: en
title: Google Sheets: New Businesses Without a Website, Weekly
description: >-
  A Google Sheet that fills itself every Monday with the companies registered last week that have no website yet, each with a ready opening line. UK, US states and France.
---
# A Google Sheet of new businesses without a website, every Monday

About half of the companies registered each week have no domain name at their name: in the week of 23 November 2026, about 5,900 in the UK, 3,200 in New York, Colorado and Connecticut alone and 1,100 in France ([counted every Monday](https://euroscrape.com/data/uk-new-companies-without-website)). For a web designer, a local SEO agency or a sign maker, that is next week's call list.

This guide gives you a script to paste into Google Sheets. Every Monday it calls the [No-Website Leads](https://apify.com/euroscrape/no-website-leads) Actor on Apify and appends the companies registered in the last 7 days that have no website yet, with the domain they already own when there is one, and a factual opening line for each:

> Congratulations on registering Iron & Wood Cabins Ltd on 30 November 2026: you own ironandwoodcabins.co.uk, but there is no site on it yet.

To see the companies of one place before setting anything up: the free [new US companies this week](https://euroscrape.com/tools/us-new-companies-this-week) tool lists a state's filings and checks their domain names in your browser, and [new French companies without a website](https://euroscrape.com/tools/new-french-companies-without-website) does the same for a French département.

## What you need

- A Google account and an empty Google Sheet.
- An Apify account. A free account includes monthly credit, enough to try a weekly run.
- Your Apify API token: in Apify Console, open **Settings**, then **API & Integrations**.

## Step 1: paste the script

In your sheet, open **Extensions**, then **Apps Script**. Delete what is in the editor and paste this:

```javascript
// New businesses without a website into Google Sheets, with the EuroScrape "No-Website Leads" Actor on Apify.
// Change INPUT to pick your country, your towns and your trades.
var ACTOR = 'euroscrape~no-website-leads';
var INPUT = { countries: ['UK'], ukLocations: ['Manchester'], registeredInLastDays: 7,
  output: 'noWebsite', maxItems: 200, monitorName: 'google-sheet' };
var COLUMNS = ['registeredOn', 'name', 'country', 'city', 'postcode', 'activity',
  'websiteStatus', 'domain', 'openingLine', 'companyNumber', 'sourceUrl'];
var SHEET_NAME = 'No website yet';

function importNoWebsiteLeads() {
  var token = PropertiesService.getScriptProperties().getProperty('APIFY_TOKEN');
  if (!token) {
    throw new Error('Add your Apify token in Project Settings > Script properties, as APIFY_TOKEN.');
  }
  var url = 'https://api.apify.com/v2/acts/' + ACTOR + '/run-sync-get-dataset-items';
  var response = UrlFetchApp.fetch(url, {
    method: 'post',
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + token },
    payload: JSON.stringify(INPUT),
    muteHttpExceptions: true
  });
  var code = response.getResponseCode();
  if (code < 200 || code >= 300) {
    throw new Error('Apify answered ' + code + ': ' + response.getContentText().slice(0, 300));
  }
  // One row per company without a website; the summary row of the run is left out.
  var leads = JSON.parse(response.getContentText()).filter(function (item) {
    return item.type === 'lead';
  });

  var book = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = book.getSheetByName(SHEET_NAME) || book.insertSheet(SHEET_NAME);
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(COLUMNS);
    sheet.setFrozenRows(1);
  }

  // Never write the same company twice, even when you run the script by hand.
  var idColumn = COLUMNS.indexOf('sourceUrl') + 1;
  var known = {};
  if (sheet.getLastRow() > 1) {
    sheet.getRange(2, idColumn, sheet.getLastRow() - 1, 1).getValues().forEach(function (row) {
      known[row[0]] = true;
    });
  }
  var rows = leads.filter(function (lead) {
    return !known[lead.sourceUrl];
  }).map(function (lead) {
    return COLUMNS.map(function (key) { return cell(lead[key]); });
  });
  if (rows.length) {
    sheet.getRange(sheet.getLastRow() + 1, 1, rows.length, COLUMNS.length).setValues(rows);
  }
  Logger.log(rows.length + ' new companies without a website added.');
}

// Text coming from a register is written as text, never as a formula.
function cell(value) {
  if (value === null || value === undefined) return '';
  if (typeof value === 'string' && /^[=+@-]/.test(value)) return "'" + value;
  return value;
}
```

## Step 2: add your token, outside the code

In the Apps Script editor, open **Project Settings** (the gear), scroll to **Script properties**, and add a property named `APIFY_TOKEN` with your token as its value. The script reads it from there and sends it in a request header: it is never written in the code, in a cell or in a web address.

## Step 3: run it once

Back in the editor, choose `importNoWebsiteLeads` and click **Run**. Google asks you to authorise the script to edit this spreadsheet and to call an external service: that service is `api.apify.com`. A tab named "No website yet" appears with one row per company.

## Step 4: run it every Monday

Open **Triggers** (the clock), click **Add Trigger**, choose `importNoWebsiteLeads`, **Time-driven**, **Week timer**, **Every Monday**, and an hour in the morning.

Because the input has a `monitorName`, the Actor remembers what it has already delivered under that name: each Monday returns only companies it has not returned before. You pay $0.005 per company without a website, plus $0.003 per run; companies that already have a site, and holding or property companies, cost nothing.

## Choose your area and your trades

Change the `INPUT` line. A few real inputs:

```javascript
// New York State, every company without a website filed in the last 7 days
var INPUT = { countries: ['US'], usStates: ['NY'], registeredInLastDays: 7, output: 'noWebsite',
  maxItems: 500, monitorName: 'google-sheet-ny' };

// Restaurants and takeaways registered in London
var INPUT = { countries: ['UK'], ukLocations: ['London'], registeredInLastDays: 7,
  activityKeywords: ['restaurant', 'takeaway'], output: 'noWebsite', maxItems: 200, monitorName: 'google-sheet-london-food' };

// New companies in the Rhône (France) that already bought their domain, but have no site on it
var INPUT = { countries: ['FR'], frDepartments: ['69'], registeredInLastDays: 14, output: 'newDomain',
  maxItems: 200, monitorName: 'google-sheet-rhone' };
```

The `output` modes: `noWebsite` (no site at all), `noDomain` (not even a domain), `newDomain` (a domain bought around the registration date with no site on it: the warmest lead), `all` (every new company, with its website status).

## Using the opening line

The `openingLine` column only states what the register and the check show: the company's name, its registration date (in France, the start of activity when the notice gives no registration date) and, when there is one, the domain it owns. Use it as the first sentence of a letter, a call script or a message to the company's own channels, then say what you do. The companies are legal entities; French sole traders, who are people, are never returned.

## Related

- [New businesses without a website: the first web-design lead](https://euroscrape.com/guides/new-businesses-without-website)
- [Google Sheets script for new US companies, every day](https://euroscrape.com/guides/google-sheets-new-us-companies)
- [One week of company registers, checked domain by domain](https://euroscrape.com/articles/28-new-companies-without-website-weekly)
