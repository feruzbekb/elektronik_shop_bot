from datetime import datetime, timedelta
from database.db import read_json, write_json

ORDERS_FILE = "database/orders.json"


def create_order(user_id: int, customer_info: dict, items: list, total_price: int):
    orders = read_json(ORDERS_FILE, [])
    new_id = len(orders) + 1

    # Olib ketish bo'lsa 1 kunda, yetkazib berish bo'lsa 3 kunda yetib boradi
    days = 1 if customer_info["delivery_type"] == "Olib ketish" else 3
    delivery_date = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")

    order = {
        "id": new_id,
        "user_id": user_id,
        "full_name": customer_info["full_name"],
        "age": customer_info["age"],
        "passport_id": customer_info["passport_id"],
        "photo_id": customer_info["photo_id"],
        "payment_type": customer_info["payment_type"],
        "delivery_type": customer_info["delivery_type"],
        "address": customer_info["address"],
        "items": items,
        "total_price": total_price,
        "status": "Rasmiylashtirildi",
        "created_date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "delivery_date": delivery_date,
    }
    orders.append(order)
    write_json(ORDERS_FILE, orders)
    return order


def get_user_orders(user_id: int):
    orders = read_json(ORDERS_FILE, [])
    return [o for o in orders if o["user_id"] == user_id]


def get_all_orders():
    return read_json(ORDERS_FILE, [])