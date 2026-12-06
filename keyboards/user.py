from telegram import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from config import CHANNEL_URL


def subscription_keyboard():
    buttons = [
        [InlineKeyboardButton("📢 Kanalga obuna bo'lish", url=CHANNEL_URL)],
        [InlineKeyboardButton("✅ Tekshirish", callback_data="check_sub")],
    ]
    return InlineKeyboardMarkup(buttons)


def main_menu_keyboard():
    buttons = [
        ["🛍 Katalog", "🛒 Savatcha"],
        ["👤 Mening profilim", "ℹ️ Biz haqimizda"],
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)


def profile_menu_keyboard():
    buttons = [
        ["📦 Mening xaridlarim"],
        ["🔙 Asosiy menyuga"],
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)


def categories_keyboard(categories: list):
    buttons = [
        [InlineKeyboardButton(cat["name"], callback_data=f"cat_{cat['id']}")]
        for cat in categories
    ]
    return InlineKeyboardMarkup(buttons)


def products_keyboard(products: list):
    buttons = [
        [InlineKeyboardButton(f"{p['name']} - {p['price']} so'm", callback_data=f"prod_{p['id']}")]
        for p in products
    ]
    buttons.append([InlineKeyboardButton("⬅️ Orqaga", callback_data="back_to_cats")])
    return InlineKeyboardMarkup(buttons)


def product_detail_keyboard(product_id: int, category_id: int):
    buttons = [
        [InlineKeyboardButton("🛒 Savatchaga qo'shish", callback_data=f"add_{product_id}")],
        [InlineKeyboardButton("⬅️ Orqaga", callback_data=f"back_cat_{category_id}")],
    ]
    return InlineKeyboardMarkup(buttons)


def cart_keyboard():
    buttons = [
        [InlineKeyboardButton("📝 Rasmiylashtirish", callback_data="checkout")],
        [InlineKeyboardButton("🗑 Savatchani tozalash", callback_data="clear_cart")],
    ]
    return InlineKeyboardMarkup(buttons)


def phone_keyboard():
    buttons = [
        [KeyboardButton("📱 Telefon raqamni yuborish", request_contact=True)],
        ["❌ Bekor qilish"],
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True, one_time_keyboard=True)


def payment_keyboard():
    buttons = [
        ["💵 Naqd pul", "💳 Karta orqali"],
        ["❌ Bekor qilish"],
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True, one_time_keyboard=True)


def delivery_keyboard():
    buttons = [
        ["🏃 Olib ketish", "🚚 Yetkazib berish"],
        ["❌ Bekor qilish"],
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True, one_time_keyboard=True)