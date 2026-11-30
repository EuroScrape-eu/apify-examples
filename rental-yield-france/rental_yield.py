"""Gross rental yield of French towns, from real sale prices (DVF) and the French State's rent map.

Runs the "DVF Scraper France" Actor on Apify with includeRentalYield: every sale of the towns you give (price, price per
m2, surface, rooms, energy rating) with the gross yield it implies at the commune's asking rent, and for each town the
median gross yield of apartments, by size.

    pip install apify-client
    export APIFY_TOKEN=your_token
    python rental_yield.py --towns Montluçon Saint-Étienne 69003
    python rental_yield.py --towns 33000 --years 2024 2025 2026 --types apartment house --max-sales 500

Runs are billed to your own Apify account: $0.0005 per sale plus $0.003 per run, the first 20 sales of every run free;
the yields and the summaries cost nothing extra.
"""
import argparse
import csv
import os

from apify_client import ApifyClient

parser = argparse.ArgumentParser()
parser.add_argument("--towns", nargs="+", required=True, help="town names, postcodes (33000, 69003 for Lyon 3e) or INSEE codes")
parser.add_argument("--years", nargs="*", type=int, default=[2025, 2026], help="sale years, 2021 to 2026")
parser.add_argument("--types", nargs="*", default=["apartment"], help="apartment, house")
parser.add_argument("--max-sales", type=int, default=200, help="sales written per town (the summary uses all matching sales)")
parser.add_argument("--out", default="sales_with_yield.csv")
args = parser.parse_args()

run_input = {
    "locations": args.towns,
    "years": args.years,
    "propertyTypes": args.types,
    "includeRentalYield": True,
    "maxSalesPerLocation": args.max_sales,
}

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("euroscrape/france-property-prices").call(run_input=run_input)
rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
sales = [r for r in rows if r.get("type") == "sale"]
summaries = [r for r in rows if r.get("type") == "locationSummary"]

fields = ["location", "date", "propertyType", "rooms", "surface", "price", "pricePerM2", "city", "inseeCode",
          "energyRating", "rentIndicatorPerM2", "grossRentalYieldPct", "rentIndicatorReliable"]
with open(args.out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    for s in sales:
        w.writerow(s)
print(f"{len(sales)} sale(s) written to {args.out}")

for s in summaries:
    y = s.get("rentalYield") or {}
    flats = y.get("apartments") or {}
    small, large = y.get("apartments1to2Rooms") or {}, y.get("apartments3RoomsOrMore") or {}
    print(f"\n{s.get('location')}: {s.get('salesMatching')} matching sales")
    print(f"  median gross yield of apartments: {flats.get('medianGrossYieldPct')}% ({flats.get('sales')} sales with a yield)")
    print(f"  1-2 rooms: {small.get('medianGrossYieldPct')}%, 3 rooms or more: {large.get('medianGrossYieldPct')}%")
    for c in (y.get("apartmentsByCommune") or [])[:5]:
        print(f"  {c.get('city')}: {c.get('medianGrossYieldPct')}% (asking rent {c.get('rentIndicatorPerM2')} EUR/m2/month, "
              f"median price {c.get('medianPricePerM2')} EUR/m2, {c.get('sales')} sales)")
