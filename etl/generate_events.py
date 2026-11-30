# This script generates synthetic user events (views, carts, purchases)
# for the e-commerce store and saves them in lake/bronze/events.json
# Run: ~/datai-env/bin/python etl/generate_events.py
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

# Seed the random generator so results are the same every run
random.seed(42)

NUM_USERS = 500
PRODUCT_IDS = list(range(1, 21))


def generate_user_events(user_id, base_time):
    # Generate a realistic event journey for one user: view -> cart -> purchase
    events = []
    current_time = base_time
    viewed = random.sample(PRODUCT_IDS, k=random.randint(1, 3))
    for product_id in viewed:
        current_time += timedelta(minutes=random.randint(1, 10))
        events.append({
            "user_id": user_id,
            "event_type": "view",
            "product_id": product_id,
            "event_time": current_time.isoformat(),
        })
    # 30% of viewers add a product to the cart
    if random.random() < 0.30:
        product_id = random.choice(viewed)
        current_time += timedelta(minutes=random.randint(1, 15))
        events.append({
            "user_id": user_id,
            "event_type": "add_to_cart",
            "product_id": product_id,
            "event_time": current_time.isoformat(),
        })
        # 25% of cart users complete the purchase (75% abandon the cart)
        if random.random() < 0.25:
            current_time += timedelta(minutes=random.randint(1, 30))
            events.append({
                "user_id": user_id,
                "event_type": "purchase",
                "product_id": product_id,
                "event_time": current_time.isoformat(),
            })
    return events


def main():
    # Generate events for 500 users and save them in the bronze layer
    bronze_dir = Path(__file__).parent.parent / "lake" / "bronze"
    bronze_dir.mkdir(parents=True, exist_ok=True)
    base_time = datetime(2026, 11, 30, 9, 0, 0)
    all_events = []
    for user_num in range(1, NUM_USERS + 1):
        user_id = f"user_{user_num:03d}"
        user_time = base_time + timedelta(minutes=random.randint(0, 600))
        all_events.extend(generate_user_events(user_id, user_time))
    output_path = bronze_dir / "events.json"
    with open(output_path, "w") as f:
        json.dump(all_events, f, indent=2)
    print(f"Saved {len(all_events)} events to {output_path}")
    print("Done!")


if __name__ == "__main__":
    main()