from telegram import Update
from telegram.ext import CallbackContext, ConversationHandler
from utils.helpers import is_admin, format_price
from keyboards.admin import admin_menu_keyboard, admin_categories_keyboard
from keyboards.user import main_menu_keyboard
from services.product_service import get_categories, add_product
from services.order_service import get_all_orders

CHOOSE_CAT, ENTER_NAME, ENTER_PRICE, ENTER_DESC, ENTER_IMAGE = range(5)


def admin_command(update: Update, context: CallbackContext):
    if not is_admin(update.effective_user.id):
        update.message.reply_text("⛔ Sizda admin huquqi yo'q.")
        return
    update.message.reply_text("👨‍💻 Admin panelga xush kelibsiz:", reply_markup=admin_menu_keyboard())


def back_to_main_menu(update: Update, context: CallbackContext):
    update.message.reply_text("Asosiy menyu:", reply_markup=main_menu_keyboard())


def all_orders_admin(update: Update, context: CallbackContext):
    if not is_admin(update.effective_user.id):
        return
    orders = get_all_orders()
    if not orders:
        update.message.reply_text("Hozircha buyurtmalar yo'q.")
        return

    text = "📋 **Barcha buyurtmalar:**\n\n"
    for o in orders[-10:]:
        text += f"#{o['id']} | {o['full_name']} | {format_price(o['total_price'])} | Yetib borish: {o['delivery_date']}\n"
    update.message.reply_text(text, parse_mode="Markdown")


def start_add_product(update: Update, context: CallbackContext):
    if not is_admin(update.effective_user.id):
        return ConversationHandler.END
    categories = get_categories()
    update.message.reply_text(
        "1-qadam: Mahsulot kategoriyasini tanlang:",
        reply_markup=admin_categories_keyboard(categories),
    )
    return CHOOSE_CAT


def choose_category_step(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    context.user_data["new_cat_id"] = int(query.data.split("_")[2])
    query.edit_message_text("2-qadam: Mahsulot nomini kiriting:")
    return ENTER_NAME


def enter_name_step(update: Update, context: CallbackContext):
    context.user_data["new_name"] = update.message.text
    update.message.reply_text("3-qadam: Mahsulot narxini kiriting (faqat raqamda):")
    return ENTER_PRICE


def enter_price_step(update: Update, context: CallbackContext):
    if not update.message.text.isdigit():
        update.message.reply_text("❌ Iltimos, narxni faqat raqamlarda kiriting:")
        return ENTER_PRICE
    context.user_data["new_price"] = int(update.message.text)
    update.message.reply_text("4-qadam: Mahsulot haqida to'liq tavsif yozing:")
    return ENTER_DESC


def enter_desc_step(update: Update, context: CallbackContext):
    context.user_data["new_desc"] = update.message.text
    update.message.reply_text("5-qadam: Mahsulot rasmi havolasini (URL) yuboring:")
    return ENTER_IMAGE


def enter_image_step(update: Update, context: CallbackContext):
    image_url = update.message.text
    product = add_product(
        category_id=context.user_data["new_cat_id"],
        name=context.user_data["new_name"],
        price=context.user_data["new_price"],
        description=context.user_data["new_desc"],
        image=image_url,
    )
    update.message.reply_text(
        f"✅ Mahsulot muvaffaqiyatli qo'shildi!\n📦 {product['name']} — {format_price(product['price'])}",
        reply_markup=admin_menu_keyboard(),
    )
    return ConversationHandler.END


def cancel_add_product(update: Update, context: CallbackContext):
    update.message.reply_text("❌ Bekor qilindi.", reply_markup=admin_menu_keyboard())
    return ConversationHandler.END