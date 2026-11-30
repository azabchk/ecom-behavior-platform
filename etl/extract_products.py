# This script extracts all products from the Fake Store API
# and saves them as a raw JSON file in lake/bronze/
# Run: ~/datai-env/bin/python etl/extract_products.py
import requests
import json
from pathlib import Path


def fetch_products():
    # Fetch all products from the Fake Store API
    url = "https://fakestoreapi.com/products"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def save_raw(products, bronze_dir):
    # Save the raw products list as a JSON file in the bronze layer
    output_path = bronze_dir / "products.json"
    with open(output_path, "w") as f:
        json.dump(products, f, indent=2)
    print(f"Saved {len(products)} products to {output_path}")


def main():
    # Extract all products into lake/bronze/
    bronze_dir = Path(__file__).parent.parent / "lake" / "bronze"
    bronze_dir.mkdir(parents=True, exist_ok=True)
    products = fetch_products()
    save_raw(products, bronze_dir)
    print("Done!")


if __name__ == "__main__":
    main()