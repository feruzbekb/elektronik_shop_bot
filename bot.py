from telegram.ext import (
    Updater,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ConversationHandler,
    Filters,
)
from config import BOT_TOKEN
from handlers.start import (
    start_command,
    check_sub_callback,
    profile_handler,
    about_handler,
)
from handlers.products import (
    catalog_handler,
    category_callback,
    product_detail_callback,
)
from handlers.cart import (
    add_to_cart_callback,
    show_cart_handler,
    clear_cart_callback,
)
from handlers.orders import (
    start_checkout,
    get_full_name,
    get_phone,
    get_age,
    get_passport,
    get_photo,
    get_payment,
    get_delivery,
    get_address,
    cancel_checkout,
    my_orders_handler,
    FULL_NAME,
    PHONE,
    AGE,
    PASSPORT,
    PHOTO,
    PAYMENT,
    DELIVERY,
    ADDRESS,
)
from handlers.admin import (
    admin_command,
    back_to_main_menu,
    all_orders_admin,
    start_add_product,
    choose_category_step,
    enter_name_step,
    enter_price_step,
    enter_desc_step,
    enter_image_step,
    cancel_add_product,
    CHOOSE_CAT,
    ENTER_NAME,
    ENTER_PRICE,
    ENTER_DESC,
    ENTER_IMAGE,
)


def main():
    updater = Updater(token=BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    # 1. Buyurtmani rasmiylashtirish suhbati (ConversationHandler)
    checkout_conv = ConversationHandler(
        entry_points=[CallbackQueryHandler(start_checkout, pattern="^checkout$")],
        states={
            FULL_NAME: [MessageHandler(Filters.text & ~Filters.command, get_full_name)],
            PHONE: [
                MessageHandler(
                    Filters.contact
                    | (Filters.text & ~Filters.command & ~Filters.regex("^❌ Bekor qilish$")),
                    get_phone,
                )
            ],
            AGE: [MessageHandler(Filters.text & ~Filters.command, get_age)],
            PASSPORT: [MessageHandler(Filters.text & ~Filters.command, get_passport)],
            PHOTO: [MessageHandler(Filters.photo, get_photo)],
            PAYMENT: [MessageHandler(Filters.text & ~Filters.command, get_payment)],
            DELIVERY: [MessageHandler(Filters.text & ~Filters.command, get_delivery)],
            ADDRESS: [MessageHandler(Filters.text & ~Filters.command, get_address)],
        },
        fallbacks=[
            MessageHandler(Filters.regex("^❌ Bekor qilish$"), cancel_checkout),
            CommandHandler("cancel", cancel_checkout),
        ],
    )
    dp.add_handler(checkout_conv)

    # 2. Admin mahsulot qo'shish suhbati
    add_product_conv = ConversationHandler(
        entry_points=[MessageHandler(Filters.regex("^➕ Mahsulot qo'shish$"), start_add_product)],
        states={
            CHOOSE_CAT: [CallbackQueryHandler(choose_category_step, pattern="^admin_cat_")],
            ENTER_NAME: [MessageHandler(Filters.text & ~Filters.command, enter_name_step)],
            ENTER_PRICE: [MessageHandler(Filters.text & ~Filters.command, enter_price_step)],
            ENTER_DESC: [MessageHandler(Filters.text & ~Filters.command, enter_desc_step)],
            ENTER_IMAGE: [MessageHandler(Filters.text & ~Filters.command, enter_image_step)],
        },
        fallbacks=[CommandHandler("cancel", cancel_add_product)],
    )
    dp.add_handler(add_product_conv)

    # Buyruqlar
    dp.add_handler(CommandHandler("start", start_command))
    dp.add_handler(CommandHandler("admin", admin_command))

    # Majburiy obuna tekshirish
    dp.add_handler(CallbackQueryHandler(check_sub_callback, pattern="^check_sub$"))

    # Matnli tugmalar (ReplyKeyboard)
    dp.add_handler(MessageHandler(Filters.regex("^🛍 Katalog$"), catalog_handler))
    dp.add_handler(MessageHandler(Filters.regex("^🛒 Savatcha$"), show_cart_handler))
    dp.add_handler(MessageHandler(Filters.regex("^👤 Mening profilim$"), profile_handler))
    dp.add_handler(MessageHandler(Filters.regex("^📦 Mening xaridlarim$"), my_orders_handler))
    dp.add_handler(MessageHandler(Filters.regex("^ℹ️ Biz haqimizda$"), about_handler))
    dp.add_handler(MessageHandler(Filters.regex("^📋 Barcha buyurtmalar$"), all_orders_admin))
    dp.add_handler(MessageHandler(Filters.regex("^🔙 Asosiy menyuga$"), back_to_main_menu))

    # Inline tugmalar (CallbackQuery)
    dp.add_handler(CallbackQueryHandler(category_callback, pattern="^(cat_|back_to_cats|back_cat_)"))
    dp.add_handler(CallbackQueryHandler(product_detail_callback, pattern="^prod_"))
    dp.add_handler(CallbackQueryHandler(add_to_cart_callback, pattern="^add_"))
    dp.add_handler(CallbackQueryHandler(clear_cart_callback, pattern="^clear_cart$"))

    print("🤖 Elektronik Shop Bot ishga tushdi...")
    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()