from database.db import read_json, write_json
from services.product_service import get_product_by_id

CARTS_FILE = "database/carts.json"


def get_user_cart(user_id: int):
    carts = read_json(CARTS_FILE, {})
    return carts.get(str(user_id), [])


def add_to_cart(user_id: int, product_id: int):
    carts = read_json(CARTS_FILE, {})
    uid = str(user_id)
    if uid not in carts:
        carts[uid] = []

    # Agar mahsulot savatchada bo'lsa, sonini oshiramiz
    for item in carts[uid]:
        if item["product_id"] == product_id:
            item["quantity"] += 1
            write_json(CARTS_FILE, carts)
            return

    carts[uid].append({"product_id": product_id, "quantity": 1})
    write_json(CARTS_FILE, carts)


def clear_cart(user_id: int):
    carts = read_json(CARTS_FILE, {})
    carts[str(user_id)] = []
    write_json(CARTS_FILE, carts)


def get_cart_details(user_id: int):
    cart_items = get_user_cart(user_id)
    details = []
    total_price = 0

    for item in cart_items:
        product = get_product_by_id(item["product_id"])
        if product:
            subtotal = product["price"] * item["quantity"]
            total_price += subtotal
            details.append({
                "name": product["name"],
                "price": product["price"],
                "quantity": item["quantity"],
                "subtotal": subtotal,
            })
    return details, total_price