from telegram import Update
from telegram.ext import CallbackContext, ConversationHandler
from services.cart_service import get_cart_details, clear_cart
from services.order_service import create_order, get_user_orders
from keyboards.user import (
    main_menu_keyboard,
    payment_keyboard,
    delivery_keyboard,
    subscription_keyboard,
)
from utils.helpers import format_price, check_subscription
from config import ADMIN_ID

# Rasmiylashtirish bosqichlari
FULL_NAME, AGE, PASSPORT, PHOTO, PAYMENT, DELIVERY, ADDRESS = range(7)


def start_checkout(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    user_id = query.from_user.id

    details, total_price = get_cart_details(user_id)
    if not details:
        query.edit_message_text("Savatchangiz bo'sh.")
        return ConversationHandler.END

    query.message.reply_text("1/6. Ism va familiyangizni kiriting:")
    return FULL_NAME


def get_full_name(update: Update, context: CallbackContext):
    context.user_data["full_name"] = update.message.text
    update.message.reply_text("2/6. Yoshingizni kiriting (masalan: 22):")
    return AGE


def get_age(update: Update, context: CallbackContext):
    if not update.message.text.isdigit():
        update.message.reply_text("❌ Iltimos, yoshingizni faqat raqamda kiriting:")
        return AGE
    context.user_data["age"] = int(update.message.text)
    update.message.reply_text("3/6. Pasport seriya va raqamingizni kiriting (masalan: AD1234567):")
    return PASSPORT


def get_passport(update: Update, context: CallbackContext):
    context.user_data["passport_id"] = update.message.text.upper()
    update.message.reply_text("4/6. Shaxsingizni tasdiqlash uchun rasmingizni (selfie yoki pasport rasmi) yuboring:")
    return PHOTO


def get_photo(update: Update, context: CallbackContext):
    if not update.message.photo:
        update.message.reply_text("❌ Iltimos, rasm yuboring:")
        return PHOTO
    context.user_data["photo_id"] = update.message.photo[-1].file_id
    update.message.reply_text("5/6. To'lov turini tanlang:", reply_markup=payment_keyboard())
    return PAYMENT


def get_payment(update: Update, context: CallbackContext):
    text = update.message.text
    if text not in ["💵 Naqd pul", "💳 Karta orqali"]:
        update.message.reply_text("Iltimos, tugmalardan birini tanlang:", reply_markup=payment_keyboard())
        return PAYMENT
    context.user_data["payment_type"] = text
    update.message.reply_text("6/6. Yetkazib berish usulini tanlang:", reply_markup=delivery_keyboard())
    return DELIVERY


def get_delivery(update: Update, context: CallbackContext):
    text = update.message.text
    if text == "🏃 Olib ketish":
        context.user_data["delivery_type"] = "Olib ketish"
        context.user_data["address"] = "Topshirish punkti (Chilonzor)"
        return finish_order(update, context)
    elif text == "🚚 Yetkazib berish":
        context.user_data["delivery_type"] = "Yetkazib berish"
        update.message.reply_text("Yetkazib berish manzilini to'liq yozing:")
        return ADDRESS
    else:
        update.message.reply_text("Iltimos, tugmalardan birini tanlang:", reply_markup=delivery_keyboard())
        return DELIVERY


def get_address(update: Update, context: CallbackContext):
    context.user_data["address"] = update.message.text
    return finish_order(update, context)


def finish_order(update: Update, context: CallbackContext):
    user = update.effective_user
    details, total_price = get_cart_details(user.id)

    order = create_order(user.id, context.user_data, details, total_price)
    clear_cart(user.id)

    update.message.reply_text(
        f"✅ **Buyurtmangiz muvaffaqiyatli rasmiylashtirildi!**\n\n"
        f"🆔 Buyurtma raqami: #{order['id']}\n"
        f"💰 Jami summa: {format_price(total_price)}\n"
        f"💳 To'lov turi: {order['payment_type']}\n"
        f"🚚 Usul: {order['delivery_type']} ({order['address']})\n"
        f"📅 Taxminiy yetib borish sanasi: **{order['delivery_date']}**\n\n"
        f"Buyurtmangizni **👤 Mening profilim -> 📦 Mening xaridlarim** bo'limidan kuzatishingiz mumkin.",
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard(),
    )

    if ADMIN_ID:
        admin_text = (
            f"🔔 **Yangi buyurtma #{order['id']}**\n"
            f"👤 Mijoz: {order['full_name']} ({order['age']} yosh)\n"
            f"🪪 Pasport: {order['passport_id']}\n"
            f"💳 To'lov: {order['payment_type']}\n"
            f"🚚 Usul: {order['delivery_type']} - {order['address']}\n"
            f"📅 Yetib borish sanasi: {order['delivery_date']}\n"
            f"💰 Summa: {format_price(total_price)}"
        )
        context.bot.send_photo(
            chat_id=ADMIN_ID,
            photo=order["photo_id"],
            caption=admin_text,
            parse_mode="Markdown",
        )

    return ConversationHandler.END


def cancel_checkout(update: Update, context: CallbackContext):
    update.message.reply_text("❌ Rasmiylashtirish bekor qilindi.", reply_markup=main_menu_keyboard())
    return ConversationHandler.END


def my_orders_handler(update: Update, context: CallbackContext):
    user_id = update.effective_user.id
    if not check_subscription(context.bot, user_id):
        update.message.reply_text(
            "Botdan foydalanish uchun quyidagi kanallarga a'zo bo'ling:",
            reply_markup=subscription_keyboard(),
        )
        return

    orders = get_user_orders(user_id)
    if not orders:
        update.message.reply_text("📦 Sizda hali xaridlar mavjud emas.")
        return

    text = "📦 **Mening xaridlarim:**\n\n"
    for o in orders:
        items_names = ", ".join([f"{i['name']} ({i['quantity']} ta)" for i in o["items"]])
        place_label = "Topshirish punktiga yetib borish sanasi" if o["delivery_type"] == "Olib ketish" else "Manzilga yetib borish sanasi"

        text += (
            f"🆔 **Buyurtma #{o['id']}**\n"
            f"🛍 Mahsulotlar: {items_names}\n"
            f"💰 Summa: {format_price(o['total_price'])}\n"
            f"💳 To'lov: {o['payment_type']}\n"
            f"📍 Manzil: {o['address']}\n"
            f"📅 **{place_label}: {o['delivery_date']}**\n"
            f"📌 Holati: {o['status']}\n"
            f"━━━━━━━━━━━━━━━━━━\n"
        )
    update.message.reply_text(text, parse_mode="Markdown")