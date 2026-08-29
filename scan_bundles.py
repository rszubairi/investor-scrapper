import requests
import re

with open("home_page.html") as f:
    html = f.read()

js_files = re.findall(r'src=\"(/_next/static/chunks/[^\"]+)\"', html)

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
}

for js in js_files:
    url = f"https://app.thornfield.ai{js}"
    res = requests.get(url, headers=headers)
    if res.status_code == 200:
        text = res.text
        # Search for API URLs, fetch calls, tRPC, Convex, Supabase, GraphQL, etc.
        matches = re.findall(r'\"(/[a-zA-Z0-9_\-/]+)\"', text)
        interesting = [m for m in matches if any(k in m.lower() for k in ["api", "investor", "firm", "search", "contact", "trpc", "graphql"])]
        if interesting:
            print(f"File {js}: found {set(interesting)}")
