"""Recompute every number used in the one-pager into results.json. Inputs: data/tags/customer_claims.tsv,
data/raw/pricing.txt and the CIA time-savings table in data/raw/commercial-insurance-associates-case-study.txt."""
import csv, json, re
rows = [r for r in csv.reader(open("data/tags/customer_claims.tsv"), delimiter="\t") if r and not r[0].startswith("#")]
cols = "customer tier employees seats pilot_people pilot_weeks rollout_path hours_per_week hourly_rate adoption quality task_time source_slug".split()
recs = [dict(zip(cols, r)) for r in rows]
def has(v): return v not in ("NA", "")
units = {"hours per week": sum(has(r["hours_per_week"]) for r in recs),
         "adoption %": sum(has(r["adoption"]) for r in recs),
         "error or quality": sum(has(r["quality"]) for r in recs),
         "time per task": sum(has(r["task_time"]) for r in recs),
         "rollout path": sum(has(r["rollout_path"]) for r in recs)}
# Lite list price from the public pricing page
p = open("data/raw/pricing.txt").read()
lite_year = int(re.search(r"\$([\d,]+) per seat per year", p).group(1).replace(",", ""))
ent_min = int(re.search(r"(\d+)-seat minimum", p).group(1))
# CIA: weekly hours table (must sum to the published 330) and seats 70-75
cia = open("data/raw/commercial-insurance-associates-case-study.txt").read().split("\n")
i = cia.index("Weekly hours saved"); tbl = []
j = i + 1
while j + 3 < len(cia) and re.fullmatch(r"\d+ hrs", cia[j + 3] or ""):
    tbl.append({"workflow": cia[j], "per_week": int(cia[j + 1]), "hrs_each": float(cia[j + 2].split()[0]), "weekly": int(cia[j + 3].split()[0])})
    j += 4
weekly = sum(t["weekly"] for t in tbl)
assert weekly == 330, weekly
rate, seats = 50, (70, 75)
per_seat_wk = [round(weekly / s, 2) for s in seats[::-1]]
per_seat_yr_usd = [round(weekly / s * 52 * rate) for s in seats[::-1]]
multiple = [round(v / lite_year, 1) for v in per_seat_yr_usd]
# pilot length spread and what a faster pilot is worth for one CIA-sized account at Lite list price (floor)
pilots = {r["customer"]: int(r["pilot_weeks"]) for r in recs if has(r["pilot_weeks"])}
weeks_saved = max(pilots.values()) - min(pilots.values())
acct_arr_floor = seats[0] * lite_year
pulled_forward = round(acct_arr_floor * weeks_saved / 52)
out = {"stories": len(recs), "units_reported": units, "lite_price_per_seat_year": lite_year, "enterprise_min_seats": ent_min,
       "cia_table": tbl, "cia_weekly_hours": weekly, "cia_hours_per_seat_week": per_seat_wk,
       "cia_value_per_seat_year_usd_at_50": per_seat_yr_usd, "value_to_lite_price_multiple": multiple,
       "pilot_weeks": pilots, "pilot_weeks_spread": weeks_saved, "cia_size_account_arr_at_lite_floor": acct_arr_floor,
       "revenue_pulled_forward_per_account_floor": pulled_forward,
       "company_public": {"agencies": "300+", "users": "10,000+", "top100_share": "more than a quarter (Series B post); 30% (customers page)"}}
json.dump(out, open("results.json", "w"), indent=1)
print(json.dumps(out, indent=1))
