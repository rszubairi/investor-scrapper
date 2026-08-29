with open("next_f_chunks.txt") as f:
    text = f.read()

# Let's search for API routes, fetch endpoints, or table fields in text
import re

print("Searching for api endpoints in chunks...")
api_endpoints = re.findall(r'/[a-zA-Z0-9_\-/]+\??[a-zA-Z0-9_=&%]*', text)
unique_apis = set([ep for ep in api_endpoints if 'api' in ep or 'investor' in ep or 'search' in ep or 'graphql' in ep])
for api in sorted(unique_apis):
    print("API candidate:", api)

print("\n--- Next_f Chunk 26 snippet ---")
print(text[:2000])
