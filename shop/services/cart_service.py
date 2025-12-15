# shop/services/cart_service.py
from django.db import transaction
from shop.models import Cart, CartItem, Product

def get_or_create_cart(request):
    # Agar login bo'lsa user cart
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return cart
    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key
    cart, _ = Cart.objects.get_or_create(session_key=session_key)
    return cart

def get_cart_items(cart):
    return cart.items.select_related("product").all()
