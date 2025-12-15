# shop/services/order_service.py
from django.db import transaction
from decimal import Decimal
from shop.models import Order, OrderItem
from shop.services.cart_service import get_cart_items

class OrderService:
    @staticmethod
    def calculate_total(cart_items):
        total = Decimal("0.00")
        for it in cart_items:
            total += (it.product.price * it.quantity)
        return total

    @staticmethod
    def create_order_from_cart(user, serializer, cart, telegram_username=None):
        """
        Business logic for creating order from cart
        Returns created order
        """
        cart_items = get_cart_items(cart)
        if not cart_items.exists():
            raise ValueError("Cart is empty")

        total = OrderService.calculate_total(cart_items)

        with transaction.atomic():
            order = serializer.save(total_amount=total, user=(user if user.is_authenticated else None),
                                    telegram_username=telegram_username)
            order_items = [
                OrderItem(
                    order=order,
                    product_name=item.product.name,
                    product_price=item.product.price,
                    quantity=item.quantity
                )
                for item in cart_items
            ]
            OrderItem.objects.bulk_create(order_items)
            # clear cart items
            cart_items.delete()

            return order
