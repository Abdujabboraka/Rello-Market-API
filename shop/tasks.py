# shop/tasks.py
from celery import shared_task
from .services.telegram_service import send_order_to_admin_sync  # sync helper in service

@shared_task(bind=True, max_retries=3, default_retry_delay=10)
def send_order_to_admin_task(self, order_id):
    try:
        send_order_to_admin_sync(order_id)
    except Exception as exc:
        raise self.retry(exc=exc)
