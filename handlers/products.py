from telegram import Update
from telegram.ext import CallbackContext
from services.product_service import (
    get_categories,
    get_products_by_category,
    get_product_by_id,
)
from keyboards.user import (
    subscription_keyboard,
    categories_keyboard,
    products_keyboard,
    product_detail_keyboard,
)
from utils.helpers import format_price, check_subscription


def catalog_handler(update: Update, context: CallbackContext):
    if not check_subscription(context.bot, update.effective_user.id):
        update.message.reply_text(
            "Botdan foydalanish uchun quyidagi kanallarga a'zo bo'ling:",
            reply_markup=subscription_keyboard(),
        )
        return

    categories = get_categories()
    update.message.reply_text(
        "📂 Kategoriyani tanlang:",
        reply_markup=categories_keyboard(categories),
    )


def category_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()

    if query.data == "back_to_cats":
        categories = get_categories()
        query.edit_message_text(
            "📂 Kategoriyani tanlang:",
            reply_markup=categories_keyboard(categories),
        )
        return

    # Rasm xabaridan orqaga qaytganda rasmni o'chirib matn yuboramiz
    if query.data.startswith("back_cat_"):
        category_id = int(query.data.split("_")[2])
        products = get_products_by_category(category_id)
        query.message.delete()
        context.bot.send_message(
            chat_id=query.from_user.id,
            text="📱 Mahsulotni tanlang:",
            reply_markup=products_keyboard(products),
        )
        return

    category_id = int(query.data.split("_")[1])
    products = get_products_by_category(category_id)

    if not products:
        query.edit_message_text(
            "Bu kategoriyada hozircha mahsulot yo'q.",
            reply_markup=categories_keyboard(get_categories()),
        )
        return

    query.edit_message_text(
        "📱 Mahsulotni tanlang:",
        reply_markup=products_keyboard(products),
    )


def product_detail_callback(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()

    product_id = int(query.data.split("_")[1])
    product = get_product_by_id(product_id)

    if not product:
        query.edit_message_text("Mahsulot topilmadi.")
        return

    caption = (
        f"📦 **{product['name']}**\n\n"
        f"📝 Tavsif: {product['description']}\n"
        f"💰 Narxi: **{format_price(product['price'])}**"
    )

    # Eski matnli xabarni o'chirib, rasm bilan mahsulot ma'lumotini yuboramiz
    query.message.delete()
    image_url = product.get("image", "https://via.placeholder.com/400")
    context.bot.send_photo(
        chat_id=query.from_user.id,
        photo=image_url,
        caption=caption,
        parse_mode="Markdown",
        reply_markup=product_detail_keyboard(product["id"], product["category_id"]),
    )