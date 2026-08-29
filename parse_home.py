from bs4 import BeautifulSoup
import json
import re

with open("home_page.html") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

# Look for script tags with json or NEXT_DATA
scripts = soup.find_all("script")
print(f"Total script tags: {len(scripts)}")

for i, script in enumerate(scripts):
    if script.string:
        if "__NEXT_DATA__" in script.string or "self.__next_f" in script.string or "investor" in script.string.lower():
            print(f"Script {i}: length {len(script.string)}, sample: {script.string[:100]}")

# Search for any embedded JSON data or NEXT_DATA
next_data = soup.find("script", id="__NEXT_DATA__")
if next_data:
    print("Found __NEXT_DATA__!")
    data = json.loads(next_data.string)
    with open("next_data.json", "w") as f:
        json.dump(data, f, indent=2)

# Also let's inspect next_f payloads (App Router)
next_f_matches = re.findall(r'self\.__next_f\.push\((.*?)\)', html)
print(f"Found {len(next_f_matches)} next_f chunks")

with open("next_f_chunks.txt", "w") as f:
    for chunk in next_f_matches:
        f.write(chunk + "\n---CHUNK---\n")

