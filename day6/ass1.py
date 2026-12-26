

jobs=[
    {"client": "Kamau","boxes_used": 30, "price_per_box": 1800},
    {"client": "Mutua", "boxes_used": 48, "price_per_box": 2100},
    {"client": "Odhiambo", "boxes_used": 20, "price_per_box": 1600},
    {"client": "Wanjiru", "boxes_used": 60, "price_per_box" :2200},
]

total=0
revenue=0

for job in jobs:
    total+=job["boxes_used"]
    revenue+=job["boxes_used"]*job["price_per_box"]
    
print(f"Total:{total}")
print(f"Revenue:KES {revenue}")    