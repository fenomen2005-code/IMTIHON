# 📝 Blog API System

Django REST Framework yordamida yozilgan Token Authentication asosidagi Blog API loyihasi

---

## 📌 Loyiha haqida

Bu backend API tizimi bo'lib, foydalanuvchilar quyidagilarni qila oladi:

- Ro'yxatdan o‘tish
- Login qilish (token olish)
- Profilni ko‘rish va yangilash
- Blog post yaratish
- Postlarga comment yozish
- Postlarga like bosish
- Postlarni ko‘rish, qidirish, filter va ordering qilish

---

## 🚀 Loyihani ishga tushirish

```bash
git clone https://github.com/username/blog-api.git
cd blog-api

python -m venv venv

# Mac/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt

# .env fayl yaratish va bu fayldaga quidagilarni yozish shart

SECRET_KEY=

DEBUG=

ALLOWED_HOSTS=
