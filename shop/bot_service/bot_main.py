import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "rello.settings")
django.setup()

from telebot import TeleBot, types
from django.conf import settings
from shop.models import Order

bot = TeleBot(settings.TELEGRAM_BOT_TOKEN, threaded=True)

@bot.callback_query_handler(func=lambda call: call.data.startswith("status_") or call.data.startswith("view_"))
def callback_handler(call):
    try:
        data = call.data.split("_", 2)
        if len(data) < 2:
            bot.answer_callback_query(call.id, "Xato")
            return
        action = data[1]
        order_id = data[2] if len(data) > 2 else None
        order = Order.objects.filter(id=order_id).first()
        if not order:
            bot.answer_callback_query(call.id, "Buyurtma topilmadi")
            return

        mapping = {
            "paid": ("paid", "To'lov tasdiqlandi"),
            "processing": ("processing", "Tayyorlanmoqda"),
            "shipping": ("processing", "Yetkazilmoqda"),
            "delivered": ("delivered", "Yetkazib berildi"),
            "canceled": ("canceled", "Bekor qilindi"),
        }
        if action == "view":
            # send details
            items = "\n".join([f"• {it.product_name} x{it.quantity}" for it in order.items.all()])
            bot.send_message(call.message.chat.id, f"Order #{order.id}\n{items}\nStatus: {order.get_status_display()}")
            bot.answer_callback_query(call.id, "Batafsil yuborildi")
            return

        if action in mapping:
            new_status, human = mapping[action]
            order.status = new_status
            order.save()
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=f"Buyurtma #{order.id} -> {human}")
            bot.answer_callback_query(call.id, human)
    except Exception as e:
        print("Callback error", e)
        bot.answer_callback_query(call.id, "Xato yuz berdi")

if __name__ == "__main__":
    bot.infinity_polling(skip_pending=True)
