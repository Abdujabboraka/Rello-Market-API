# Rello Market

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2.9-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Rello Market – bu Django asosida yaratilgan e-commerce platforma bo‘lib, zamonaviy **admin dashboard** (Jazzmin), REST API, JWT autentifikatsiya, savatcha va buyurtmalar, hamda Telegram orqali admin xabarnomalarini qo‘llab-quvvatlaydi.

---

## Features / Xususiyatlar

- **Foydalanuvchi autentifikatsiyasi:** Ro‘yxatdan o‘tish, login, logout JWT orqali
- **Mahsulotlar va kategoriyalar:** CRUD operatsiyalar, mahsulot rasmlari inline qo‘llab-quvvatlanadi
- **Savatcha:** Login qilmagan foydalanuvchi uchun sessiya asosida ham ishlaydi
- **Buyurtmalar:** Savatchadan buyurtma yaratish, OrderItem boshqaruvi, statuslar
- **Telegram xabarnomalar:** Yangi buyurtmalar adminlarga Telegram orqali yuboriladi
- **REST API:** Django REST Framework bilan, Swagger va ReDoc orqali hujjatlashtirilgan
- **Admin panel:** Jazzmin bilan zamonaviy, dark theme va maxsus ikonlar

---

## Installation / O‘rnatish

### 1. Loyihani klonlash

```bash
git clone https://github.com/yourusername/rello.git
cd rello
2. Virtual muhit yaratish va faollashtirish
bash
Copy code
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
3. Kutubxonalarni o‘rnatish
bash
Copy code
pip install -r requirements.txt
4. Migratsiyalarni qo‘llash
bash
Copy code
python manage.py migrate
5. Superuser yaratish
bash
Copy code
python manage.py createsuperuser
6. Serverni ishga tushirish
bash
Copy code
python manage.py runserver
Admin panelga kirish: http://127.0.0.1:8000/admin

API Endpoints
Authentication
Endpoint	Method	Description
/api/auth/register/	POST	Ro‘yxatdan o‘tish
/api/auth/login/	POST	Login, JWT token qaytaradi
/api/auth/logout/	POST	Logout, refresh token blacklist qilinadi

Categories & Products
Endpoint	Method	Description
/api/categories/	GET/POST	Kategoriyalar ro‘yxati / yaratish
/api/products/	GET/POST	Mahsulotlar ro‘yxati / yaratish
/api/products/<id>/	GET/PUT/DELETE	Mahsulotni olish, yangilash, o‘chirish
/api/product-images/	GET/POST	Mahsulot rasmlari

Cart / Savatcha
Endpoint	Method	Description
/api/cart/	GET	Joriy foydalanuvchi savatchasi
/api/cart-items/	GET/POST	Savatcha elementlarini ko‘rish / qo‘shish
/api/cart-items/<id>/	GET/PUT/DELETE	Savatcha elementini boshqarish

Orders / Buyurtmalar
Endpoint	Method	Description
/api/orders/	GET/POST	Buyurtmalar ro‘yxati / yaratish
/api/orders/<id>/	GET/PUT/DELETE	Buyurtmani olish / yangilash / o‘chirish
/api/order-items/	GET/POST	Buyurtma elementlari ro‘yxati / yaratish
/api/order-items/<id>/	GET/PUT/DELETE	Buyurtma elementini boshqarish

API Documentation
Swagger UI: http://127.0.0.1:8000/api/docs/

ReDoc: http://127.0.0.1:8000/api/redoc/

Configuration / Sozlamalar
Jazzmin Admin
settings.py ichida:

python
Copy code
JAZZMIN_SETTINGS = {
    "site_title": "Rello Market Admin",
    "site_header": "Rello Market Dashboard",
    "welcome_sign": "Welcome to Rello Admin",
    "theme": "dark",
    "dark_mode_theme": "darkly",
}
Maxsus ikonlar, dark theme va zamonaviy UI

Buttons va formalar uchun stilar sozlangan

Telegram Bot
TELEGRAM_BOT_TOKEN – Bot token

TELEGRAM_ADMIN_CHAT_ID – Admin chat ID

Yangi buyurtmalar avtomatik xabarnoma yuboriladi