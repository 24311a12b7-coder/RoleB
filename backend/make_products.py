import json, random

rng = random.Random(42)
categories = ["phones", "laptops", "audio", "watches", "cameras"]
products = [{"id": i, "name": i.replace("_", " "), "category": c, "price": p}
            for i, c, p in [("iphone_17", "phones", 79999),
                            ("samsung_s25", "phones", 74999),
                            ("macbook_air", "laptops", 99999)]]
for n in range(1, 198):
    c = rng.choice(categories)
    products.append({"id": f"prod_{n:03}", "name": f"{c} item {n}",
                     "category": c, "price": rng.randrange(999, 99999)})
with open("data/products.json", "w") as f:
    json.dump(products, f, indent=2)