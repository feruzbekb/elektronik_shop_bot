from telegram import Bot
from config import ADMIN_ID, CHANNEL_ID


def format_price(price: int) -> str:
    return f"{price:,}".replace(",", " ") + " so'm"


def is_admin(user_id: int) -> bool:
    return user_id == ADMIN_ID


def check_subscription(bot: Bot, user_id: int) -> bool:
    if not CHANNEL_ID:
        return True
    try:
        member = bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        return member.status in ["creator", "administrator", "member"]
    except Exception:
        return False