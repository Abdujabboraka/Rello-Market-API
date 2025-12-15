from django.contrib import admin
from .models import Category, Product, ProductImage, Cart, CartItem, Order, OrderItem, User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

# ---------------- USER ----------------
class UserAdmin(BaseUserAdmin):
    # Add phone_number to the list display in the admin
    list_display = ('username', 'email', 'first_name', 'last_name', 'phone_number', 'is_staff', 'is_active')

    # Add phone_number to the fieldsets (edit view)
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Extra Info', {'fields': ('phone_number',)}),
    )

    # Add phone_number to add user form
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Extra Info', {'fields': ('phone_number',)}),
    )

admin.site.register(User, UserAdmin)



# ---------------- CATEGORY ----------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ('name',)

# ---------------- PRODUCT IMAGE INLINE ----------------
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 5

# ---------------- PRODUCT ----------------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'available', 'created_at')
    list_filter = ('available', 'category')
    search_fields = ('name', 'description')
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductImageInline]  # Inline goes here

# ---------------- PRODUCT IMAGE ADMIN ----------------
@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('product', 'image')

# ---------------- CART ITEM INLINE ----------------
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0

# ---------------- CART ----------------
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    inlines = [CartItemInline]
    list_display = ('id', 'user', 'session_key', 'created_at')
    search_fields = ('user__username', 'session_key')

# ---------------- ORDER ITEM INLINE ----------------
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

# ---------------- ORDER ----------------
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'phone', 'status', 'total_amount', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer_name', 'address', 'phone')
    inlines = [OrderItemInline]  # Show order items inline

# ---------------- ORDER ITEM ADMIN ----------------
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product_name', 'product_price', 'quantity')
    search_fields = ('order__customer_name', 'product_name')
