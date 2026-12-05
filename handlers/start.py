from telegram import Update
from telegram.ext import CallbackContext
from database.db import read_json, write_json
from keyboards.user import (
    subscription_keyboard,
    main_menu_keyboard,
    profile_menu_keyboard,
)
from utils.helpers import check_subscription

USERS_FILE = "database/users.json"


def start_command(update: Update, context: CallbackContext):
    user = update.effective_user
    users = read_json(USERS_FILE, {})

    if str(user.id) not in users:
        users[str(user.id)] = {
            "full_name": user.full_name,
            "username": user.username,
        }
        write_json(USERS_FILE, users)

    # Majburiy obunani tekshirish
    if not check_subscription(context.bot, user.id):
        update.message.reply_text(
            "Botdan foydalanish uchun quyidagi kanallarga a'zo bo'ling:",
            reply_markup=subscription_keyboard(),
        )
        return

    update.message.reply_text(
        f"Assalomu alaykum, {user.first_name}! 👋\n"
        f"Botdan foydalanishingiz mumkin:",
        reply_markup=main_menu_keyboard(),
    )


def check_sub_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    user_id = query.from_user.id

    if check_subscription(context.bot, user_id):
        query.answer("✅ Obuna tasdiqlandi!")
        query.message.delete()  # Oldingi obuna oynasini yopish
        context.bot.send_message(
            chat_id=user_id,
            text="✅ Botdan foydalanishingiz mumkin!",
            reply_markup=main_menu_keyboard(),
        )
    else:
        query.answer("❌ Siz hali kanalga a'zo bo'lmadingiz!", show_alert=True)


def profile_handler(update: Update, context: CallbackContext):
    user = update.effective_user
    update.message.reply_text(
        f"👤 **Mening profilim**\n\n"
        f"Ism: {user.full_name}\n"
        f"ID: `{user.id}`",
        parse_mode="Markdown",
        reply_markup=profile_menu_keyboard(),
    )


def about_handler(update: Update, context: CallbackContext):
    update.message.reply_text(
        "🏪 **Elektronik Shop**\n"
        "Eng so'nggi rusumdagi smartfonlar, noutbuklar, aksessuarlar va aqlli soatlar do'koni.\n"
        "📍 Topshirish punkti: Toshkent shahri, Chilonzor tumani\n"
        "📞 Aloqa: +998 90 123 45 67",
        parse_mode="Markdown",
    )