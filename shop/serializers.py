from rest_framework import serializers
from .models import (
    OrderItem, Order, CartItem, Cart,
    ProductImage, Product, Category
)
from django.contrib.auth import get_user_model

User = get_user_model()

# ---------------- USER LOGIN ----------------
class UserLoginSerializer(serializers.Serializer):
    identifier = serializers.CharField(
        max_length=150,
        help_text="Username or Email"
    )
    password = serializers.CharField(write_only=True)


# ---------------- USER REGISTER ----------------
class UserRegisterSerializer(serializers.ModelSerializer):
    username = serializers.CharField(required=True)
    email = serializers.EmailField(required=False, allow_blank=True)
    phone_number = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ["id", "username", "email", 'phone_number', "password"]

    def validate_phone_number(self, value):
        if User.objects.filter(phone_number=value).exists():
            raise serializers.ValidationError("Phone number already in use.")
        return value

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            phone_number=validated_data.get("phone_number"),
            password=validated_data["password"]
        )

# ---------------- USER LOGOUT ----------------
class UserLogoutSerializer(serializers.Serializer):
    """Faqat refresh tokenni qabul qilish uchun serializator."""
    refresh = serializers.CharField()

# ---------------- PRODUCT ----------------
class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = "__all__"


class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = "__all__"


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


# ---------------- CART ----------------
class CartItemSerializer(serializers.ModelSerializer):


    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        source='product',  # product_id qiymatini product maydoniga o'tkazish
        write_only=True  # Faqat yozish uchun (kirish)
    )

    # Mahsulot haqida to'liq ma'lumotni o'qish uchun alohida e'lon qilamiz
    product_details = ProductSerializer(source='product', read_only=True)

    class Meta:
        model = CartItem
        # product_id ni kirishda, product_details ni chiqishda ishlatamiz
        fields = ['id', 'cart', 'product_id', 'product_details', 'quantity']
        # cart maydoni perform_create da avtomatik to'ldiriladi
        read_only_fields = ['cart']


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)

    class Meta:
        model = Cart
        fields = "__all__"


# ---------------- ORDER ----------------
class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = "__all__"
        read_only_fields = ["product_name", "product_price"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = "__all__"
