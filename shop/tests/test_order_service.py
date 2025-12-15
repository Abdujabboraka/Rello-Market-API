from django.test import TestCase
from shop.models import Product, Cart, CartItem, Order
from shop.services.order_service import OrderService
from rest_framework.test import APIRequestFactory
from shop.serializers import OrderSerializer

class OrderServiceTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name="P", slug="p", price="100.00", category_id=1)
        self.cart = Cart.objects.create()
        CartItem.objects.create(cart=self.cart, product=self.product, quantity=2)

    def test_create_order_from_cart(self):
        serializer = OrderSerializer(data={"customer_name":"A","phone":"123","address":"X"})
        serializer.is_valid(raise_exception=True)
        order = OrderService.create_order_from_cart(user=None, serializer=serializer, cart=self.cart, telegram_username=None)
        self.assertEqual(order.total_amount, 200.00)
        self.assertEqual(order.items.count(), 1)
