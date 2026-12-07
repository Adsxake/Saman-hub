# SAMAN HUB Core 0.1

Bu — SAMAN HUB loyihasining birinchi ishlaydigan poydevori.

## Hozir mavjud
- Premium qoramtir Kivy interfeysi
- SQLite lokal baza
- Owner boshlang'ich profili
- Tezkor savdo kiritish
- Naqd + karta + plastik taqsimoti
- To'lovlar yig'indisini tekshirish
- Savdoni tasdiqlash oynasi
- Savdo tarixini ko'rish
- Owner/Admin barcha savdolarni, Seller faqat o'z savdolarini ko'rishi uchun DB qoidasi

## Hozircha ulanmagan
- Haqiqiy login va parol boshqaruvi
- Admin/sotuvchi qo'shish ekrani
- Owner tahrirlash oynasi
- Cloud backup va sinxronlash
- EGO AI
- My Day va RAP Studio
- Android bildirishnomalari

## Muhim
Bu prototip. Hozircha ilova ichida faol foydalanuvchi demo sifatida Owner hisoblanadi.
Real do'konda ishlatishdan oldin login, rollar, xavfsizlik, audit va zaxira nusxa modullarini to'liq yakunlash kerak.

## Build haqida
Buildozer odatda Linux muhitida ishlaydi. Termuxning o'zida Android APK yig'ish har doim ham ishonchli emas.
Loyihani Linux kompyuterda yoki mos Linux build muhitida yig'ish tavsiya qilinadi.

Linux buyruqlari:
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install buildozer cython
buildozer android debug
```

APK odatda `bin/` papkasida hosil bo'ladi.
