"""Demo ma'lumotlar yaratish skripti"""
import os
import sys
import django
import shutil

os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

# Django loyiha papkasini sys.path ga qo'shish
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from django.contrib.auth.models import User
from blog.models import Kategoriya, Teg, Post

# Kategoriyalar yaratish
kategoriyalar = [
    'Texnologiya',
    'Dasturlash',
    'Sun\'iy intellekt',
    'Hayot tarzi',
    'Ta\'lim',
    'Sport',
]

for nom in kategoriyalar:
    kat, created = Kategoriya.objects.get_or_create(nomi=nom)
    if created:
        print(f"Kategoriya yaratildi: {nom}")

# Teglar yaratish
teglar = [
    'Python', 'Django', 'JavaScript', 'Web',
    'Frontend', 'Backend', 'AI', 'Mobil',
    'Linux', 'Git', 'Database', 'API',
]

for nom in teglar:
    teg, created = Teg.objects.get_or_create(nomi=nom)
    if created:
        print(f"Teg yaratildi: {nom}")

# Admin foydalanuvchini olish
admin = User.objects.get(username='admin')

# Media papkasini yaratish
media_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'media', 'postlar', '2026', '04')
os.makedirs(media_dir, exist_ok=True)

# Demo rasmlarni nusxalash
images_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')
demo_images = []
if os.path.exists(images_dir):
    for img_file in os.listdir(images_dir):
        if img_file.endswith(('.jpg', '.jpeg', '.png')):
            src = os.path.join(images_dir, img_file)
            dst = os.path.join(media_dir, img_file)
            shutil.copy2(src, dst)
            demo_images.append(f'postlar/2026/04/{img_file}')
            print(f"Rasm nusxalandi: {img_file}")

# Demo postlar yaratish
demo_postlar = [
    {
        'sarlavha': 'Django bilan web dasturlash',
        'matn': """Django - bu Python dasturlash tilida yozilgan bepul va ochiq kodli web framework. U "batteries included" (hamma narsa ichiga kiritilgan) falsafasi bilan ajralib turadi.

Django yordamida siz tez va oson ravishda web ilovalar yaratishingiz mumkin. Framework sizga ORM (Object-Relational Mapping), URL marshrutlash, shablon tizimi, formalar, autentifikatsiya va boshqa ko'plab imkoniyatlarni taqdim etadi.

Django quyidagi asosiy tamoyillarga asoslanadi:
- DRY (Don't Repeat Yourself) - O'zingizni takrorlamang
- MTV (Model-Template-View) arxitekturasi
- Xavfsizlik va ishonchlilik

Agar siz web dasturlashni o'rganmoqchi bo'lsangiz, Django eng yaxshi boshlanish nuqtasi bo'lishi mumkin.""",
        'kategoriya': 'Dasturlash',
        'teglar': ['Python', 'Django', 'Web', 'Backend'],
        'tasdiqlangan': True,
        'tavsiya_qilingan': True,
        'korishlar_soni': 150,
    },
    {
        'sarlavha': "Sun'iy intellektning kelajagi",
        'matn': """Sun'iy intellekt (AI) bugungi kunda texnologiya sohasining eng tez rivojlanayotgan yo'nalishlaridan biridir. AI tibbiyotdan tortib, ta'limgacha, transportdan tortib, qishloq xo'jaligacha barcha sohalarda inqilob yaratmoqda.

Kelajakda AI quyidagi sohalarda katta o'zgarishlar olib kelishi kutilmoqda:
- Avtomatlashtirish va robotika
- Tabiiy tilni qayta ishlash
- Kompyuter ko'rishi
- Avtonom transport vositalari

Ammo AI rivojlanishi bilan birga eetik masalalar ham kelib chiqmoqda. Shunday ekan, biz AI ni mas'uliyat bilan ishlatishimiz kerak.""",
        'kategoriya': "Sun'iy intellekt",
        'teglar': ['AI', 'Python'],
        'tasdiqlangan': True,
        'tavsiya_qilingan': True,
        'korishlar_soni': 230,
    },
    {
        'sarlavha': "Python dasturlash tili bo'yicha qo'llanma",
        'matn': """Python - bu o'rganish oson, kuchli va ko'p maqsadli dasturlash tili. U 1991-yilda Guido van Rossum tomonidan yaratilgan.

Python quyidagi sohalarda keng qo'llaniladi:
- Web dasturlash (Django, Flask, FastAPI)
- Ma'lumotlar tahlili (Pandas, NumPy)
- Sun'iy intellekt (TensorFlow, PyTorch)
- Avtomatlashtirish va skriptlar
- O'yin yaratish (Pygame)

Pythonning asosiy afzalliklari:
1. Sodda va tushunarli sintaksis
2. Katta kutubxonalar to'plami
3. Keng hamjamiyat
4. Cross-platform ishlash imkoniyati

Agar siz dasturlashni endigina boshlayotgan bo'lsangiz, Python eng yaxshi tanlov!""",
        'kategoriya': 'Dasturlash',
        'teglar': ['Python', 'Backend'],
        'tasdiqlangan': True,
        'tavsiya_qilingan': False,
        'korishlar_soni': 180,
    },
    {
        'sarlavha': 'Frontend texnologiyalar dunyosi',
        'matn': """Frontend dasturlash - bu veb-saytlarning foydalanuvchi ko'radigan qismini yaratish jarayoni. Bugun frontend rivojlanishi juda tez bormoqda.

Zamonaviy frontend texnologiyalar:
- HTML5 va CSS3 - asosiy qurilish bloklari
- JavaScript - interaktivlik uchun
- React, Vue, Angular - zamonaviy frameworklar
- TypeScript - JavaScript uchun tip xavfsizligi
- Tailwind CSS - utility-first CSS framework

Frontend dasturchisi bo'lish uchun quyidagilarni bilish kerak:
1. HTML/CSS asoslari
2. JavaScript dasturlash tili
3. Kamida bitta zamonaviy framework
4. Git versiya boshqaruv tizimi
5. Responsive dizayn tamoyillari""",
        'kategoriya': 'Texnologiya',
        'teglar': ['JavaScript', 'Web', 'Frontend'],
        'tasdiqlangan': True,
        'tavsiya_qilingan': False,
        'korishlar_soni': 95,
    },
    {
        'sarlavha': "Dasturchilar uchun foydali maslahatlar",
        'matn': """Dasturlash sohasida muvaffaqiyatga erishish uchun faqat kod yozish yetarli emas. Quyidagi maslahatlar sizga yordam beradi:

1. Har kuni kod yozing - amaliyot eng yaxshi o'qituvchi
2. Open source loyihalarga hissa qo'shing
3. Blog yozing va bilimlaringizni baham ko'ring
4. Yangi texnologiyalarni o'rganishdan to'xtamang
5. Muammolarni yechishda Stack Overflow dan foydalaning
6. Git dan foydalanishni o'rganing
7. Kod yozishdan oldin rejalashtiring
8. Testlar yozing
9. Kodni sharhlab yozing
10. Boshqa dasturchilar bilan hamkorlik qiling

Esda tuting: eng yaxshi dasturchi - bu o'rganishni hech qachon to'xtatmaydigan dasturchi!""",
        'kategoriya': "Ta'lim",
        'teglar': ['Git', 'Python', 'Web'],
        'tasdiqlangan': True,
        'tavsiya_qilingan': True,
        'korishlar_soni': 320,
    },
    {
        'sarlavha': 'API nima va qanday ishlaydi?',
        'matn': """API (Application Programming Interface) - bu ilovalar o'rtasida ma'lumot almashish uchun ishlatiladigan interfeys.

API turlari:
- REST API - eng keng tarqalgan tur
- GraphQL - Facebook tomonidan yaratilgan
- SOAP - eski usuldagi API
- WebSocket - real-time aloqa uchun

REST API qoidalari:
1. Client-Server arxitekturasi
2. Stateless (holatga ega emas)
3. Cacheable (keshlanadigan)
4. HTTP metodlari (GET, POST, PUT, DELETE)

Django da API yaratish uchun Django REST Framework (DRF) kutubxonasidan foydalaniladi. DRF sizga tez va oson ravishda kuchli APIlar yaratish imkonini beradi.""",
        'kategoriya': 'Texnologiya',
        'teglar': ['API', 'Backend', 'Django', 'Web'],
        'tasdiqlangan': True,
        'tavsiya_qilingan': False,
        'korishlar_soni': 145,
    },
    {
        'sarlavha': 'Ma\'lumotlar bazasi bilan ishlash',
        'matn': """Ma'lumotlar bazasi (Database) - har qanday ilovaning asosiy qismlaridan biri. To'g'ri ma'lumotlar bazasini tanlash va u bilan samarali ishlash juda muhim.

Asosiy ma'lumotlar bazasi turlari:
- Relyatsion (SQL): PostgreSQL, MySQL, SQLite
- NoSQL: MongoDB, Redis, Cassandra

Django ORM orqali ma'lumotlar bazasi bilan ishlash juda oson:
- Modellar yaratish
- Migratsiyalar boshqarish
- QuerySet yordamida so'rovlar yozish
- Ma'lumotlarni filtrlash va saralash

Muhim maslahatlar:
1. Indekslar qo'llang
2. N+1 muammosidan qoching (select_related, prefetch_related)
3. Katta ma'lumotlar uchun pagination ishlating""",
        'kategoriya': 'Dasturlash',
        'teglar': ['Database', 'Django', 'Backend'],
        'tasdiqlangan': False,  # Tasdiqlanmagan post
        'tavsiya_qilingan': False,
        'korishlar_soni': 0,
    },
]

for i, data in enumerate(demo_postlar):
    kategoriya = Kategoriya.objects.get(nomi=data['kategoriya'])
    
    post, created = Post.objects.get_or_create(
        sarlavha=data['sarlavha'],
        defaults={
            'matn': data['matn'],
            'kategoriya': kategoriya,
            'muallif': admin,
            'tasdiqlangan': data['tasdiqlangan'],
            'tavsiya_qilingan': data['tavsiya_qilingan'],
            'korishlar_soni': data['korishlar_soni'],
        }
    )
    
    if created:
        # Rasm qo'shish (agar mavjud bo'lsa)
        if demo_images and i < len(demo_images):
            post.rasm = demo_images[i]
            post.save()
        
        # Teglar qo'shish
        for teg_nomi in data['teglar']:
            teg = Teg.objects.get(nomi=teg_nomi)
            post.teglar.add(teg)
        
        print(f"Post yaratildi: {data['sarlavha']} (Tasdiqlangan: {data['tasdiqlangan']})")

print("\nDemo ma'lumotlar muvaffaqiyatli yaratildi!")
print(f"Kategoriyalar: {Kategoriya.objects.count()}")
print(f"Teglar: {Teg.objects.count()}")
print(f"Postlar: {Post.objects.count()}")
print(f"  - Tasdiqlangan: {Post.objects.filter(tasdiqlangan=True).count()}")
print(f"  - Tasdiqlanmagan: {Post.objects.filter(tasdiqlangan=False).count()}")
