from telegram import Update
from telegram.ext import CallbackContext
from services.cart_service import add_to_cart, get_cart_details, clear_cart
from keyboards.user import cart_keyboard
from utils.helpers import format_price


def add_to_cart_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    product_id = int(query.data.split("_")[1])
    user_id = query.from_user.id

    add_to_cart(user_id, product_id)
    query.answer("✅ Mahsulot savatchaga qo'shildi!", show_alert=True)


def show_cart_handler(update: Update, context: CallbackContext):
    user_id = update.effective_user.id
    details, total_price = get_cart_details(user_id)

    if not details:
        update.message.reply_text("🛒 Savatchangiz hozircha bo'sh.")
        return

    text = "🛒 **Sizning savatchangiz:**\n\n"
    for i, item in enumerate(details, start=1):
        text += f"{i}. {item['name']} — {item['quantity']} ta × {format_price(item['price'])} = {format_price(item['subtotal'])}\n"

    text += f"\n💰 **Jami summa:** {format_price(total_price)}"
    update.message.reply_text(text, parse_mode="Markdown", reply_markup=cart_keyboard())


def clear_cart_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    clear_cart(query.from_user.id)
    query.edit_message_text("🗑 Savatcha tozalandi.")