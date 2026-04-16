"""
Generate realistic sample data for the dbt Data Warehouse.
Uses Faker to create orders, customers, products, and exchange rates.
"""
import os
import random
import csv
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()
Faker.seed(42)
random.seed(42)

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "sample_data")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── Configuration ──
NUM_CUSTOMERS = 500
NUM_PRODUCTS = 200
NUM_ORDERS = 10000
DATE_START = datetime(2025, 4, 1)
DATE_END = datetime(2026, 4, 16)

SEGMENTS = ["Enterprise", "SMB", "Individual"]
STATUSES = ["completed", "completed", "completed", "completed", "pending", "cancelled"]
COUNTRIES = {
    "Egypt": ["Cairo", "Giza", "Alexandria", "October City"],
    "UAE": ["Dubai", "Abu Dhabi", "Sharjah"],
    "Saudi Arabia": ["Riyadh", "Jeddah", "Dammam"],
    "Jordan": ["Amman", "Irbid", "Zarqa"],
    "Germany": ["Berlin", "Munich", "Frankfurt"],
}
CATEGORIES = {
    "Electronics": ["Laptops", "Smartphones", "Tablets", "Accessories", "Audio"],
    "Software": ["Licenses", "Subscriptions", "Support"],
    "Services": ["Consulting", "Training", "Implementation"],
    "Hardware": ["Networking", "Storage", "Servers"],
}


def generate_customers():
    """Generate customer dimension data."""
    rows = []
    for i in range(1, NUM_CUSTOMERS + 1):
        country = random.choice(list(COUNTRIES.keys()))
        city = random.choice(COUNTRIES[country])
        rows.append({
            "customer_id": f"CUST-{i:05d}",
            "customer_name": fake.name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "segment": random.choice(SEGMENTS),
            "country": country,
            "city": city,
            "created_at": fake.date_between(DATE_START - timedelta(days=365), DATE_END),
        })
    return rows


def generate_products():
    """Generate product dimension data."""
    rows = []
    pid = 1
    for category, subcategories in CATEGORIES.items():
        for subcat in subcategories:
            for _ in range(random.randint(3, 8)):
                cost = round(random.uniform(10, 5000), 2)
                markup = random.uniform(1.1, 2.5)
                rows.append({
                    "product_id": f"PROD-{pid:04d}",
                    "product_name": f"{fake.company()} {subcat} {random.choice(['Pro', 'Max', 'Lite', 'Plus', 'X'])}",
                    "category": category,
                    "subcategory": subcat,
                    "unit_cost": cost,
                    "unit_price": round(cost * markup, 2),
                })
                pid += 1
    return rows


def generate_orders(customers, products):
    """Generate order fact data."""
    rows = []
    customer_ids = [c["customer_id"] for c in customers]
    product_ids = [p["product_id"] for p in products]
    product_prices = {p["product_id"]: p["unit_price"] for p in products}

    for i in range(1, NUM_ORDERS + 1):
        order_date = fake.date_between(DATE_START, DATE_END)
        pid = random.choice(product_ids)
        qty = random.randint(1, 10)
        discount = round(random.uniform(0, 25), 2) if random.random() < 0.3 else 0

        rows.append({
            "order_id": f"ORD-{i:06d}",
            "customer_id": random.choice(customer_ids),
            "product_id": pid,
            "order_date": order_date,
            "quantity": qty,
            "discount_pct": discount,
            "status": random.choice(STATUSES),
        })
    return rows


def generate_exchange_rates():
    """Generate daily exchange rates."""
    rows = []
    bases = ["USD", "EUR", "EGP"]
    targets = {"USD": ["EUR", "GBP", "EGP", "AED", "SAR"], "EUR": ["USD", "GBP"], "EGP": ["USD", "EUR"]}
    base_rates = {"USD": 1.0, "EUR": 0.92, "EGP": 30.9}

    current = DATE_START
    while current <= DATE_END:
        for base in bases:
            for target in targets[base]:
                rate = round(base_rates.get(target, 1.0) / base_rates[base] * random.uniform(0.98, 1.02), 6)
                rows.append({
                    "base_currency": base,
                    "target_currency": target,
                    "rate": rate,
                    "effective_date": current,
                })
        current += timedelta(days=1)
    return rows


def write_csv(filename, rows):
    """Write rows to CSV."""
    if not rows:
        return
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  {filename}: {len(rows)} rows")


if __name__ == "__main__":
    print("Generating sample data...")

    customers = generate_customers()
    write_csv("customers.csv", customers)

    products = generate_products()
    write_csv("products.csv", products)

    orders = generate_orders(customers, products)
    write_csv("orders.csv", orders)

    exchange_rates = generate_exchange_rates()
    write_csv("exchange_rates.csv", exchange_rates)

    print(f"\nDone! Files saved to {OUTPUT_DIR}/")
