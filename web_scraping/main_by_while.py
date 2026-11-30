import requests
import json
import time

url = "https://catalog.onliner.by/sdapi/catalog.api/search/dram"

r = requests.get(url, params={"page": 1}, timeout=10)
data = r.json()
pages = data["page"]["last"]
print(f'Pages:{pages}')

all_products = []
count = 1
while True: 
    r = requests.get(url, params={"page": count}, timeout=10)
    data = r.json()
    if len(data["products"]) == 0 or data["products"][0]["prices"] is None:
        break
    all_products.extend(data["products"])
    count += 1
    time.sleep(1)
print(f'Pages with price:{count - 1}')
print(f'Len_all_products:{len(all_products)}')

prices = {}
urls = {}
Gb = {}
price_per_gb = {}
for item in all_products:
    if item["prices"] is not None:
        prices[item["full_name"]] = float(item["prices"]["price_min"]["amount"])
    else:
        continue
    urls[item["full_name"]] = item["html_url"]
    num_gb = item["description_list"][0]
    num = num_gb.split()
    num1 = float(num[0])
    if num[1].lower() == "mb" or num[1].lower() == "мб":
        num1 = num1 / 1024
    Gb[item["full_name"]] = num1
    price_per_gb[item["full_name"]] = float(item["prices"]["price_min"]["amount"]) / num1

min_price_name = min(prices, key = prices.get)
min_price_per_gb = min(price_per_gb, key = price_per_gb.get)

print("The minimal price")
print("="*100)
print(f'Name:{min_price_name},  Price:{prices[min_price_name]},  URL:{urls[min_price_name]}')
print(f'Price_per_gb:{prices[min_price_name] / Gb[min_price_name]}')
print("-" * 100)

print("The minimal price per Gb")
print("="*100)
print(f'Name:{min_price_per_gb},  Price:{prices[min_price_per_gb]},  URL:{urls[min_price_per_gb]}')
print(f'Price_per_gb:{price_per_gb[min_price_per_gb]}')
print("-" * 100)
