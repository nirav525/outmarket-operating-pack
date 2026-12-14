"""Fetch Outmarket's public pricing page, customers page and customer-story blog posts into data/raw/ as plain text.
Run: python3 collect.py   (re-fetches everything; raw text is gitignored)"""
import re, html, urllib.request, json, os
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131 Safari/537.36"
BASE = "https://outmarket.ai/"
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=30).read().decode("utf-8", "ignore")
def text(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", "", h, flags=re.S)
    out = []
    for l in html.unescape(re.sub(r"<[^>]+>", "\n", h)).split("\n"):
        l = l.strip()
        if l and (not out or out[-1] != l): out.append(l)
    # drop the shared footer/nav once the article ends
    for stop in ("See how Outmarket fits your", "AI for insurance brokerages. Trusted by"):
        if stop in out: out = out[: out.index(stop)]
    return "\n".join(out)
sm = get(BASE + "sitemap.xml")
urls = [u for u in re.findall(r"<loc>([^<]+)</loc>", sm)]
pages = [u for u in urls if u.rstrip("/").endswith(("/pricing", "/customers"))]
stories = [u for u in urls if "/blog/" in u and re.search(r"how-|case-study|ai-adoption|powerhouse", u)]
os.makedirs("data/raw", exist_ok=True)
index = []
for u in pages + stories:
    slug = u.rstrip("/").split("/")[-1]
    t = text(get(u))
    open(f"data/raw/{slug}.txt", "w").write(t)
    index.append({"slug": slug, "url": u, "chars": len(t)})
json.dump(index, open("data/raw/index.json", "w"), indent=1)
print(len(index), "pages saved")
