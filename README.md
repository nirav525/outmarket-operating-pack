# Nine customer stories, five units. Three numbers that add up.

**The brief:** [report/Outmarket_Operating_Pack.pdf](report/Outmarket_Operating_Pack.pdf) (1 page) · **Calculator:** `index.html` (or the GitHub Pages link for this repo)

I put this together for Outmarket's finance and strategy team. The question: what three numbers could Outmarket report the same way every week, month and quarter, from a CSM's account view up to the board?

## Findings in short

- Outmarket's 9 public customer stories prove value in 5 different units (time per task, rollout path, error rate, hours per week, adoption), so they can't be added up.
- The one story with a full hours table (CIA) works out to 4.4–4.7 hours returned per seat per week. At CIA's own $50 an hour that is $11,440–$12,257 per seat a year, 11–12x the $1,000 Lite list price.
- Pilots run 6 weeks (Virtus) to 26 weeks (JKJ). For a 70-seat account at the Lite floor price, a 20-week shorter pilot pulls about $26,900 of revenue forward.
- Recommendation: one value number (hours returned per seat per week) and two growth numbers (pilot-to-rollout weeks, seats per agency), tracked weekly per account and rolled up monthly and quarterly. Test it on the next 5 Enterprise pilots.

## How it was done

| Step | File | What it does |
|---|---|---|
| 1 | `collect.py` | Fetches the pricing page, customers page and customer-story posts listed in outmarket.ai's public sitemap (December 2026). |
| 2 | `data/tags/customer_claims.tsv` | One line per customer story: tier, seats, pilot size and length, rollout path, and each value claim. Schema at the top. |
| 3 | `analyze.py` | Recomputes every figure in the brief into `results.json` (checks CIA's table sums to the published 330 hours). |
| 4 | `report/brief.html` | The brief, printed to PDF. |
| 5 | `index.html` | The calculator, with the same defaults. |

## Limits

- Case studies come from happy customers and are their own estimates, as Outmarket published them.
- Only CIA gives a full hours table, and only JKJ and Virtus give a pilot length.
- CIA's two stories give different employee counts (130 and 200+), so the math uses seats (70–75), not employees.
- Enterprise pricing is not public; every dollar figure uses the $1,000 Lite list price as a floor.
- Tags are one reader's judgement. I used Claude to speed up the reading and checked the results myself.

Analysis from public data. Not affiliated with Outmarket.
