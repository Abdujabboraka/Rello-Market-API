import telebot
from telebot import types
from django.conf import settings
from shop.models import Order

bot = telebot.TeleBot(settings.TELEGRAM_BOT_TOKEN)


# ======================== YUBORILADIGAN XABAR FUNKSIYASI ========================= #
def send_order_to_admin(order):
    """
    Buyurtma yaratildi → Admin paneliga xabar + barcha tugmalar.
    """

    order_items = "\n".join([
        f"• {item.product_name} x {item.quantity} = {item.product_price * item.quantity} UZS"
        for item in order.items.all()
    ])

    tg_username = order.telegram_username if order.telegram_username else "❌ Kiritilmagan"

    message = f"""
🛍 *Yangi Buyurtma!*  
ID: *{order.id}*

👤 *Mijoz:* {order.customer_name}
📞 *Telefon:* {order.phone}
🏠 *Manzil:* {order.address}
💬 *Telegram:* `{tg_username}`

💰 *Summa:* *{order.total_amount} UZS*

📦 *Buyurtma tarkibi:*
{order_items}

🕒 Holat: *{order.get_status_display()}*
"""

    markup = build_status_buttons(order.id)
    bot.send_message(
        settings.TELEGRAM_ADMIN_CHAT_ID,
        message,
        parse_mode="Markdown",
        reply_markup=markup
    )


# =================== BARCHA HOLATLAR UCHUN INLINE TUGMALAR ==================== #
def build_status_buttons(order_id):
    markup = types.InlineKeyboardMarkup()

    btn1 = types.InlineKeyboardButton("✅ To‘lov tasdiqlash", callback_data=f"paid_{order_id}")
    btn2 = types.InlineKeyboardButton("🟡 Tayyorlanmoqda", callback_data=f"processing_{order_id}")
    btn3 = types.InlineKeyboardButton("📦 Yetkazilmoqda", callback_data=f"shipping_{order_id}")
    btn4 = types.InlineKeyboardButton("🚚 Yetkazib berildi", callback_data=f"delivered_{order_id}")
    btn5 = types.InlineKeyboardButton("❌ Bekor qilish", callback_data=f"cancel_{order_id}")

    markup.add(btn1)
    markup.add(btn2)
    markup.add(btn3)
    markup.add(btn4)
    markup.add(btn5)

    return markup


# ==================== CALLBACK HANDLER (ADMIN BOSGANDA) ==================== #
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    data = call.data
    parts = data.split("_")
    
    if len(parts) != 2:
        bot.answer_callback_query(call.id, "Xato format")
        return

    action, oid = parts
    order = Order.objects.filter(id=oid).first()

    if not order:
        bot.answer_callback_query(call.id, "❌ Buyurtma topilmadi")
        return

    # HAR BIR ACTIONGA MOS STATUS
    mapping = {
        "paid": ("paid", "💰 To‘lov tasdiqlandi!"),
        "processing": ("processing", "🟡 Buyurtma tayyorlanmoqda!"),
        "shipping": ("delivered", "📦 Buyurtma yetkazilmoqda!"),
        "delivered": ("delivered", "🚚 Buyurtma yetkazib berildi!"),
        "cancel": ("canceled", "❌ Buyurtma bekor qilindi!")
    }

    if action not in mapping:
        bot.answer_callback_query(call.id, "Noma’lum action")
        return

    new_status, msg = mapping[action]
    order.status = new_status
    order.save()

    # Xabarni o‘zgartiramiz
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text=f"Buyurtma *{order.id}* yangilandi:\n\n{msg}",
        parse_mode="Markdown"
    )
    bot.answer_callback_query(call.id, msg)
