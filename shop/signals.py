from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order
from .telegram_bot import send_order_to_admin

@receiver(post_save, sender=Order)
def notify_admin_on_order(sender, instance, created, **kwargs):
    """
    Yangi Buyurtma yaratilganda (created=True), Adminga Telegram orqali xabar yuboradi.
    """
    if created:
        send_order_to_admin(instance)