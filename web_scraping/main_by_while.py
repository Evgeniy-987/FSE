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
    r = requests.get(url, params={"page": count, "dramkit": ["ddr4dimm"]}, timeout=10)
    data = r.json()
    if len(data["products"]) == 0 or data["products"][0]["prices"] is None:
        break
    all_products.extend(data["products"])
    count += 1
    time.sleep(1)
print(f'Pages with price:{count - 1}')
print(f'Len_all_products:{len(all_products)}')

rams = {}
for item in all_products:
    if item["prices"] is None:
        continue
    price = float(item["prices"]["price_min"]["amount"])
    parts = item["description_list"][0].split()   
    size = float(parts[0])
    unit = parts[1].lower()
    if unit == "mb" or unit == "мб":
        size = size / 1024                          
    rams[item["full_name"]] = {
        "price": price,
        "gb": size,
        "per_gb": price / size,
        "url": item["html_url"],
    }
    
min_price_name = min(rams, key=lambda name: rams[name]["price"])
min_price_per_gb = min(rams, key=lambda name: rams[name]["per_gb"])

sorted_rams = dict(sorted(rams.items(), key=lambda item: item[1]["per_gb"]))

print("The minimal price")
print("="*70)
card = rams[min_price_name]
print(f'Name:{min_price_name},  Price:{card["price"]},  URL:{card["url"]}')
print(f'Price_per_gb:{round(card["per_gb"], 2)}')
print("_" * 70)

print("The minimal price per Gb")
print("="*70)
card = rams[min_price_per_gb]
print(f'Name:{min_price_per_gb},  Price:{card["price"]},  URL:{card["url"]}')
print(f'Price_per_gb:{round(card["per_gb"], 2)}')
print("_" * 70)

top = int(input("Enter the number of top products to display: "))
print(f"Top {top} per Gb")
print("="*70)
for x, (name, card) in enumerate(list(sorted_rams.items())[:top], start=1):
    print("**" * 50)
    print(f'{x} Name:{name},  Price:{card["price"]},  Per_gb:{round(card["per_gb"], 2)},  URL:{card["url"]}')
print("_" * 70)


