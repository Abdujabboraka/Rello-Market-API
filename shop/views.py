# DJANGO SHORTCUTS
from django.shortcuts import render
from django.db import transaction  # << YANGI
from rest_framework.views import APIView

# DJANGO AUTH
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.hashers import check_password

# DJANGO REST FRAMEWORK
from rest_framework import generics, permissions, filters, status
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError  # << YANGI
from rest_framework.throttling import AnonRateThrottle

# DJANGO FILTERS
from django_filters.rest_framework import DjangoFilterBackend

# SIMPLE JWT
from rest_framework_simplejwt.tokens import RefreshToken

# LOCAL IMPORTS
from .models import *
from .serializers import *


User = get_user_model()


# -------------------- UNIVERSAL CART FUNKSIYA --------------------
def get_or_create_cart(request):
    # Agar user login bo‘lgan bo‘lsa
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
        return cart

    # ANONIM USER → SESSION
    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key
    cart, created = Cart.objects.get_or_create(session_key=session_key)
    return cart


# -------------------- USER REGISTER --------------------
class UserRegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer
    permission_classes = [permissions.AllowAny]
    throttle_classes = [AnonRateThrottle]
    throttle_scope = 'register'




# -------------------- USER LOGIN --------------------
class UserLoginView(generics.GenericAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = UserLoginSerializer  # Serializer now has 'identifier' field
    throttle_classes = [AnonRateThrottle]
    throttle_scope = 'login'

    def post(self, request):
        # 1. Validate input data
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        identifier = serializer.validated_data.get("identifier")
        password = serializer.validated_data.get("password")

        # 2. Find user by username or email
        try:
            user = User.objects.get(username=identifier)
        except User.DoesNotExist:
            try:
                user = User.objects.get(email=identifier)
            except User.DoesNotExist:
                user = None

        # 3. Check password
        if not user or not check_password(password, user.password):
            return Response(
                {"error": "Foydalanuvchi nomi yoki parol noto‘g‘ri"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 4. Migrate anonymous cart to logged-in user
        try:
            session_key = request.session.session_key
            if session_key:
                cart = Cart.objects.filter(session_key=session_key).first()
                if cart:
                    cart.user = user
                    cart.session_key = None
                    cart.save()
        except Exception as e:
            # Optional: log the exception
            pass

        # 5. Generate JWT tokens
        refresh = RefreshToken.for_user(user)

        # 6. Return response
        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user_id": user.id,
            "username": user.username
        }, status=status.HTTP_200_OK)


# -------------------- USER LOGOUT --------------------
class UserLogoutView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = UserLogoutSerializer  # << QO'SHILDI

    def post(self, request):
        try:
            # Ma'lumotlarni validatsiya qilish (yaxshi amaliyot)
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            refresh = serializer.validated_data["refresh"]  # Endi validated_data dan olinadi
            token = RefreshToken(refresh)
            token.blacklist()
            return Response({"message": "Logout successful"}, status=status.HTTP_200_OK)

        except Exception as e:
            # Agar token noto'g'ri yoki yaroqsiz bo'lsa
            return Response({"error": "Invalid or expired token"}, status=status.HTTP_400_BAD_REQUEST)

# -------------------- CATEGORY CRUD --------------------
class CategoryListView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name"]



# -------------------- PRODUCT CRUD --------------------
class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ["category", "price", "available"]
    search_fields = ["name", "description"]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


# -------------------- PRODUCT IMAGES --------------------
class ProductImagesView(generics.ListCreateAPIView):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["product"]


# -------------------- CART (FAQAT O‘Z SAVATI) --------------------
class CartListView(generics.ListAPIView):
    serializer_class = CartSerializer

    def get_queryset(self):
        cart = get_or_create_cart(self.request)
        return Cart.objects.filter(id=cart.id)


# -------------------- CART ITEM (ANONIM + LOGIN) --------------------
class CartItemListCreateView(generics.ListCreateAPIView):
    serializer_class = CartItemSerializer

    def get_queryset(self):
        cart = get_or_create_cart(self.request)
        return CartItem.objects.filter(cart=cart)

    def perform_create(self, serializer):
        # Savatcha to'g'ri aniqlanib, serializerga biriktirilayotganini tekshiring
        cart = get_or_create_cart(self.request)

        # Bu qator CartItem obyektini yaratadi, endi serializerda product_id bor
        serializer.save(cart=cart)


class CartItemDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = CartItemSerializer

    def get_queryset(self):
        cart = get_or_create_cart(self.request)
        return CartItem.objects.filter(cart=cart)


# -------------------- ORDER CRUD --------------------
# -------------------- ORDER CRUD (Buyurtma Berish Logikasi) --------------------
# shop/views.py
# ... (boshqa kodlar)

# -------------------- ORDER CRUD --------------------
class OrderListView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ["status", "created_at", "address", "customer_name"]
    search_fields = ["customer_name", "address"]

    # Faqat login qilgan foydalanuvchilar kirishi uchun ruxsat
    # permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Faqat joriy foydalanuvchiga tegishli buyurtmalarni qaytarish
        return Order.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        cart = get_or_create_cart(self.request)
        try:
            order = OrderService.create_order_from_cart(
                user=self.request.user,
                serializer=serializer,
                cart=cart,
                telegram_username=self.request.data.get("telegram_username")
            )
        except ValueError as e:
            raise ValidationError({"error": str(e)})

        # Async: notify admin via celery
        try:
            send_order_to_admin_task.delay(order.id)
        except Exception as e:
            # log but do not fail user request
            print("Celery task enqueue failed:", e)
        cart = get_or_create_cart(self.request)
        cart_items = cart.items.all().select_related('product')

        if not cart_items:
            raise ValidationError({"error": "Savatcha bo‘sh. Buyurtma berishdan avval mahsulot qo‘shing."})

        total_amount = sum(item.product.price * item.quantity for item in cart_items)

        with transaction.atomic():
            order = serializer.save(
            total_amount=total_amount,
            user=self.request.user,
            telegram_username=self.request.data.get("telegram_username"))


            # ... (OrderItem yaratish logikasi)
            order_items_list = []
            for item in cart_items:
                # ... (OrderItem yaratish)
                order_items_list.append(
                    OrderItem(
                        order=order,
                        product_name=item.product.name,
                        product_price=item.product.price,
                        quantity=item.quantity
                    )
                )

            OrderItem.objects.bulk_create(order_items_list)
            cart_items.delete()


class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    # Faqat login qilgan foydalanuvchilar kirishi uchun ruxsat
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = OrderSerializer

    def get_queryset(self):
        # Update/Delete uchun ham faqat o'z buyurtmalarini ko'rish sharti
        return Order.objects.filter(user=self.request.user)

# -------------------- ORDER ITEMS --------------------
class OrderItemList(generics.ListCreateAPIView):
    serializer_class = OrderItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Foydalanuvchining buyurtmalariga bog'langan OrderItem larni qaytarish
        return OrderItem.objects.filter(order__user=self.request.user)

class OrderItemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
