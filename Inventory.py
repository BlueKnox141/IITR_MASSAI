store_data = [
    {"item": "tent",    "price": 120, "stock": 10, "tags": ["outdoor", "camping", "waterproof"]},
    {"item": "compass", "price": 45,  "stock": 25, "tags": ["outdoor", "navigation", "camping"]}
]

for product in store_data:
    value=product["price"] * product["stock"]
    print(f"The total value of {product['item']} in stock is: {value}")

all_unique_tags=set()
for product in store_data:
    for tag in product["tags"]:
        all_unique_tags.add(tag)
print(f"All unique tags: {all_unique_tags}")

tags_unique_to_first=set(store_data[0]["tags"]).difference(set(store_data[1]["tags"]))
print(f"Tags unique to {store_data[0]['item']}: {tags_unique_to_first}")
