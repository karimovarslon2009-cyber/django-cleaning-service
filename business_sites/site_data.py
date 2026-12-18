"""Tozalash xizmati: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'cleaning-service',
 'title': 'Tozalash xizmati',
 'category': 'Uy va ofis tozalash',
 'color': '#0b7a75',
 'hero': 'Kelasiz, qarasiz, ishonmaysiz: shu sizning uyingiz',
 'description': 'Kundalik va general tozalash, ta’mirdan keyingi tozalash, ofislar, derazalar va yumshoq mebel. Vositalar va jihozlar o‘zimizdan.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 08:00–20:00',
 'fonts': 'family=Fredoka:wght@500;600&family=Nunito+Sans:opsz,wght@6..12,400;6..12,700',
 'payments': True,
 'has_script': True,
 'labels': {'catalog': 'Xizmatlar',
            'cta': 'Tozalash buyurtmasi',
            'item': 'Buyurtma',
            'contact': 'Tozalashga buyurtma',
            'contact_text': 'Joy turi, xonalar soni va kunni yozing. Narxni telefon orqali tasdiqlaymiz.',
            'catalog_text': 'Narxlar namunaviy. Aniq narx maydon va ifloslik darajasiga qarab, ko‘rikdan keyin aytiladi.',
            'details': 'Qayerni tozalaymiz?',
            'submit': 'Buyurtmani yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Ertangi kunga joy bormi?',
            'visit_text': 'Odatda 1–2 kun ichida brigada chiqadi. Shoshilinch bo‘lsa, qo‘ng‘iroq qiling.',
            'search': 'Deraza, divan, ofis...',
            'note': ''},
 'items': [('Kundalik tozalash', 'Changni artish, pol yuvish, oshxona va hammomni tozalash.', '300 000 so‘mdan', 'Uy', '3–4 soat'),
           ('General tozalash', 'Shkaf ichi, plitkalar, eshik va radiatorlar ham tozalanadi.', '600 000 so‘mdan', 'Uy', '6–8 soat'),
           ('Ta’mirdan keyingi tozalash', 'Qurilish changi, bo‘yoq va sement dog‘larini ketkazish.', '15 000 so‘m / m²', 'Uy', '1 kun'),
           ('Ofis tozalash', 'Ish vaqtidan keyin yoki dam olish kuni.', '10 000 so‘m / m²', 'Ofis', 'kechqurun'),
           ('Deraza yuvish', 'Ikki tomonlama, rom va tokchasi bilan.', '40 000 so‘m', 'Qo‘shimcha', '1 deraza'),
           ('Divan kimyoviy tozalash', 'Dog‘ va hidni ketkazish, tez quritish.', '250 000 so‘mdan', 'Qo‘shimcha', '2 soat')],
 'faq': [('Tozalash vositalari kimdan?', 'Hammasi bizdan: vositalar, changyutgich va narvon. Bolalar va hayvonlar uchun xavfsiz vositalar bor.'),
         ('Uyda bo‘lishim shartmi?', 'Yo‘q. Kalitni qoldirsangiz bo‘ladi; ish tugagach rasm yuboramiz.'),
         ('Narx qachon aniq bo‘ladi?', 'Telefonda maydon va holatni so‘raymiz. Katta ishlar uchun oldin bepul ko‘rikka boramiz.'),
         ('Biror narsa shikastlansa-chi?', 'Brigada javobgar. Holatni darhol yozib, birga hal qilamiz.')]}
