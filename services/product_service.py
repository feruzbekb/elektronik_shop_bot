from database.db import read_json, write_json

CATEGORIES_FILE = "database/categories.json"
PRODUCTS_FILE = "database/products.json"


def get_categories():
    return read_json(CATEGORIES_FILE, [])


def get_products_by_category(category_id: int):
    products = read_json(PRODUCTS_FILE, [])
    return [p for p in products if p["category_id"] == category_id]


def get_product_by_id(product_id: int):
    products = read_json(PRODUCTS_FILE, [])
    for p in products:
        if p["id"] == product_id:
            return p
    return None


def add_product(category_id: int, name: str, price: int, description: str, image: str):
    products = read_json(PRODUCTS_FILE, [])
    new_id = max([p["id"] for p in products], default=0) + 1
    new_product = {
        "id": new_id,
        "category_id": category_id,
        "name": name,
        "price": price,
        "description": description,
        "image": image,
    }
    products.append(new_product)
    write_json(PRODUCTS_FILE, products)
    return new_product