import requests
import json
import time

url = "https://catalog.onliner.by/sdapi/catalog.api/search/dram"
r = requests.get(url, timeout=10)
print(r.status_code)
data = r.json()
products = data["products"]
print(len(products))

product = products[0]
print(product["full_name"])
print(product["html_url"])
print(json.dumps(product["prices"], ensure_ascii=False, indent=2))


for item in products:
    if item["prices"] is not None:
        price = float(item["prices"]["price_min"]["amount"])
        print(item["full_name"], price)

r2 = requests.get(url, params={"page": 2}, timeout=10)
data2 = r2.json()
products2 = data2["products"]
product2 = products2[0]
print(product2["full_name"])

pages = data2["page"]["last"]

print(pages)

all_products = {}
last_page = 4
for i in range(1, last_page):
    r = requests.get(url, params={"page": i}, timeout=10)
    data = r.json()
    products = data["products"]
    product = products[0]
    if data["prices"] is not None:
            price = float(data["prices"]["price_min"]["amount"])
    all_products["product"] = price
