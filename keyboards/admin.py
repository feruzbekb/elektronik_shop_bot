from telegram import ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton


def admin_menu_keyboard():
    buttons = [
        ["➕ Mahsulot qo'shish", "📋 Barcha buyurtmalar"],
        ["🔙 Asosiy menyuga"],
    ]
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)


def admin_categories_keyboard(categories: list):
    buttons = [
        [InlineKeyboardButton(cat["name"], callback_data=f"admin_cat_{cat['id']}")]
        for cat in categories
    ]
    return InlineKeyboardMarkup(buttons)