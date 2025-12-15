from django.urls import path
from .views import *

urlpatterns = [
    # -------- AUTH ----------
    path("auth/register/", UserRegisterView.as_view(), name="auth-register"),
    path("auth/login/", UserLoginView.as_view(), name="auth-login"),
    path("auth/logout/", UserLogoutView.as_view(), name="auth-logout"),

    # -------- CATEGORIES ----------
    path("categories/", CategoryListView.as_view(), name="category-list"),

    # -------- PRODUCTS ----------
    path("products/", ProductListCreateView.as_view(), name="product-list"),
    path("products/<int:pk>/", ProductDetailView.as_view(), name="product-detail"),

    # -------- PRODUCT IMAGES ----------
    path("product-images/", ProductImagesView.as_view(), name="product-images"),

    # -------- CART ----------
    path("cart/", CartListView.as_view(), name="cart-list"),

    # -------- CART ITEMS ----------
    path("cart-items/", CartItemListCreateView.as_view(), name="cartitem-list-create"),
    path("cart-items/<int:pk>/", CartItemDetailView.as_view(), name="cartitem-detail"),

    # -------- ORDERS ----------
    path("orders/", OrderListView.as_view(), name="order-list"),
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order-detail"),

    # -------- ORDER ITEMS ----------
    path("order-items/", OrderItemList.as_view(), name="orderitem-list"),
    path("order-items/<int:pk>/", OrderItemDetail.as_view(), name="orderitem-detail"),
]
