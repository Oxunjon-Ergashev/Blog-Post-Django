from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import F, Count
from django.utils import timezone
from datetime import timedelta
from .models import Post, Kategoriya, Teg, Izoh
from .forms import PostForma, IzohForma


def staff_required(view_func):
    """Faqat staff (admin) foydalanuvchilar uchun dekorator"""
    decorated = user_passes_test(
        lambda u: u.is_authenticated and u.is_staff,
        login_url='/akkauntlar/kirish/'
    )(view_func)
    return decorated


def asosiy_sahifa(request):
    """Asosiy sahifa — barcha bloklar bilan"""
    tasdiqlangan = Post.objects.filter(tasdiqlangan=True).select_related('muallif', 'kategoriya')

    # Eng yangi postlar
    eng_yangi = tasdiqlangan.order_by('-yaratilgan_sana')[:6]

    # Eng ko'p ko'rilgan postlar
    eng_mashhur = tasdiqlangan.order_by('-korishlar_soni')[:6]

    # Haftaning eng ommabop postlari
    hafta_oldin = timezone.now() - timedelta(days=7)
    haftalik_mashhur = tasdiqlangan.filter(
        yaratilgan_sana__gte=hafta_oldin
    ).order_by('-korishlar_soni')[:6]

    # Oyning eng ommabop postlari
    oy_oldin = timezone.now() - timedelta(days=30)
    oylik_mashhur = tasdiqlangan.filter(
        yaratilgan_sana__gte=oy_oldin
    ).order_by('-korishlar_soni')[:6]

    # Tavsiya qilingan postlar
    tavsiya_qilingan = tasdiqlangan.filter(tavsiya_qilingan=True)[:6]

    context = {
        'eng_yangi': eng_yangi,
        'eng_mashhur': eng_mashhur,
        'haftalik_mashhur': haftalik_mashhur,
        'oylik_mashhur': oylik_mashhur,
        'tavsiya_qilingan': tavsiya_qilingan,
    }
    return render(request, 'home.html', context)


def postlar_royxati(request):
    """Barcha tasdiqlangan postlar ro'yxati"""
    postlar = Post.objects.filter(tasdiqlangan=True).select_related(
        'muallif', 'kategoriya'
    ).prefetch_related('teglar').order_by('-yaratilgan_sana')
    context = {'postlar': postlar}
    return render(request, 'blog/post_royxati.html', context)


def post_tafsiloti(request, slug):
    """Post tafsiloti sahifasi"""
    post = get_object_or_404(
        Post.objects.select_related('muallif', 'kategoriya').prefetch_related('teglar'),
        slug=slug
    )

    # Faqat tasdiqlangan postlar ko'rinadi (yoki muallif o'zi ko'rsa, yoki admin)
    if not post.tasdiqlangan:
        if not request.user.is_authenticated:
            messages.warning(request, "Bu post hali tasdiqlanmagan.")
            return redirect('blog:asosiy_sahifa')
        if request.user != post.muallif and not request.user.is_staff:
            messages.warning(request, "Bu post hali tasdiqlanmagan.")
            return redirect('blog:asosiy_sahifa')

    # Ko'rishlar sonini oshirish
    Post.objects.filter(pk=post.pk).update(korishlar_soni=F('korishlar_soni') + 1)
    post.korishlar_soni += 1  # template uchun yangilash

    # Izohlar
    izohlar = post.izohlar.select_related('muallif').all()

    # Izoh formasi
    if request.method == 'POST' and request.user.is_authenticated:
        izoh_forma = IzohForma(request.POST)
        if izoh_forma.is_valid():
            izoh = izoh_forma.save(commit=False)
            izoh.post = post
            izoh.muallif = request.user
            izoh.save()
            messages.success(request, "Izohingiz qo'shildi!")
            return redirect('blog:post_tafsiloti', slug=post.slug)
    else:
        izoh_forma = IzohForma()

    # O'xshash postlar (bir xil kategoriyadan)
    oxshash_postlar = Post.objects.filter(
        tasdiqlangan=True,
        kategoriya=post.kategoriya
    ).exclude(pk=post.pk).select_related('muallif', 'kategoriya')[:4]

    context = {
        'post': post,
        'izohlar': izohlar,
        'izoh_forma': izoh_forma,
        'oxshash_postlar': oxshash_postlar,
    }
    return render(request, 'blog/post_tafsiloti.html', context)


@login_required
def post_yaratish(request):
    """Yangi post yaratish"""
    if request.method == 'POST':
        forma = PostForma(request.POST, request.FILES)
        if forma.is_valid():
            post = forma.save(commit=False)
            post.muallif = request.user
            post.tasdiqlangan = False  # Admin tasdiqlashi kerak
            post.save()
            forma.save_m2m()  # ManyToMany (teglar) saqlash
            messages.info(request, "Postingiz yuborildi! Admin tasdiqlaganidan keyin saytda chiqadi.")
            return redirect('blog:mening_postlarim')
    else:
        forma = PostForma()

    context = {'forma': forma, 'sahifa_nomi': "Yangi post yaratish"}
    return render(request, 'blog/post_forma.html', context)


@login_required
def post_tahrirlash(request, slug):
    """Postni tahrirlash (faqat muallif)"""
    post = get_object_or_404(Post, slug=slug, muallif=request.user)

    if request.method == 'POST':
        forma = PostForma(request.POST, request.FILES, instance=post)
        if forma.is_valid():
            post = forma.save(commit=False)
            post.tasdiqlangan = False  # Tahrirlanganda qayta tasdiqlash kerak
            post.save()
            forma.save_m2m()
            messages.info(request, "Post yangilandi! Admin qayta tasdiqlanadi.")
            return redirect('blog:mening_postlarim')
    else:
        forma = PostForma(instance=post)

    context = {'forma': forma, 'sahifa_nomi': "Postni tahrirlash", 'post': post}
    return render(request, 'blog/post_forma.html', context)


@login_required
def mening_postlarim(request):
    """Foydalanuvchining o'z postlari"""
    postlar = Post.objects.filter(muallif=request.user).select_related(
        'kategoriya'
    ).order_by('-yaratilgan_sana')
    context = {'postlar': postlar}
    return render(request, 'blog/mening_postlarim.html', context)


def kategoriya_postlari(request, slug):
    """Kategoriya bo'yicha postlar"""
    kategoriya = get_object_or_404(Kategoriya, slug=slug)
    postlar = Post.objects.filter(
        tasdiqlangan=True, kategoriya=kategoriya
    ).select_related('muallif', 'kategoriya').order_by('-yaratilgan_sana')
    context = {'kategoriya': kategoriya, 'postlar': postlar}
    return render(request, 'blog/kategoriya_postlari.html', context)


def teg_postlari(request, slug):
    """Teg bo'yicha postlar"""
    teg = get_object_or_404(Teg, slug=slug)
    postlar = Post.objects.filter(
        tasdiqlangan=True, teglar=teg
    ).select_related('muallif', 'kategoriya').order_by('-yaratilgan_sana')
    context = {'teg': teg, 'postlar': postlar}
    return render(request, 'blog/teg_postlari.html', context)


@login_required
def post_ochirish(request, slug):
    """Postni o'chirish (faqat muallif)"""
    post = get_object_or_404(Post, slug=slug, muallif=request.user)
    if request.method == 'POST':
        post.delete()
        messages.success(request, "Post o'chirildi!")
        return redirect('blog:mening_postlarim')
    return render(request, 'blog/post_ochirish.html', {'post': post})


# ============================================================
# ADMIN BOSHQARUV PANELI (sayt ichida)
# ============================================================

@staff_required
def boshqaruv_paneli(request):
    """Admin boshqaruv paneli — postlarni tasdiqlash, statistika"""
    # Statistika
    jami_postlar = Post.objects.count()
    tasdiqlangan_postlar = Post.objects.filter(tasdiqlangan=True).count()
    kutilayotgan_postlar = Post.objects.filter(tasdiqlangan=False).count()
    jami_foydalanuvchilar = User.objects.count()
    jami_izohlar = Izoh.objects.count()
    jami_kategoriyalar = Kategoriya.objects.count()

    # Kutilayotgan (tasdiqlanmagan) postlar
    kutilayotgan = Post.objects.filter(
        tasdiqlangan=False
    ).select_related('muallif', 'kategoriya').order_by('-yaratilgan_sana')

    # Barcha postlar (admin uchun)
    barcha_postlar = Post.objects.select_related(
        'muallif', 'kategoriya'
    ).order_by('-yaratilgan_sana')

    # Filtr
    filtr = request.GET.get('filtr', 'kutilayotgan')
    if filtr == 'tasdiqlangan':
        ko_rsatiladigan_postlar = barcha_postlar.filter(tasdiqlangan=True)
    elif filtr == 'barchasi':
        ko_rsatiladigan_postlar = barcha_postlar
    else:
        ko_rsatiladigan_postlar = kutilayotgan

    context = {
        'jami_postlar': jami_postlar,
        'tasdiqlangan_postlar': tasdiqlangan_postlar,
        'kutilayotgan_postlar': kutilayotgan_postlar,
        'jami_foydalanuvchilar': jami_foydalanuvchilar,
        'jami_izohlar': jami_izohlar,
        'jami_kategoriyalar': jami_kategoriyalar,
        'postlar': ko_rsatiladigan_postlar,
        'joriy_filtr': filtr,
    }
    return render(request, 'blog/boshqaruv_paneli.html', context)


@staff_required
def post_tasdiqlash(request, slug):
    """Postni tasdiqlash (faqat admin/staff)"""
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        post.tasdiqlangan = True
        post.save(update_fields=['tasdiqlangan'])
        messages.success(request, f"✅ \"{post.sarlavha}\" posti tasdiqlandi!")
    return redirect('blog:boshqaruv_paneli')


@staff_required
def post_rad_etish(request, slug):
    """Postni rad etish (faqat admin/staff)"""
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        post.tasdiqlangan = False
        post.save(update_fields=['tasdiqlangan'])
        messages.warning(request, f"❌ \"{post.sarlavha}\" posti rad etildi.")
    return redirect('blog:boshqaruv_paneli')


@staff_required
def post_tavsiya(request, slug):
    """Postni tavsiya qilish/bekor qilish (faqat admin/staff)"""
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        post.tavsiya_qilingan = not post.tavsiya_qilingan
        post.save(update_fields=['tavsiya_qilingan'])
        if post.tavsiya_qilingan:
            messages.success(request, f"⭐ \"{post.sarlavha}\" tavsiya qilindi!")
        else:
            messages.info(request, f"⭐ \"{post.sarlavha}\" tavsiyadan olib tashlandi.")
    return redirect('blog:boshqaruv_paneli')


@staff_required
def admin_post_ochirish(request, slug):
    """Postni admin tomonidan o'chirish"""
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        sarlavha = post.sarlavha
        post.delete()
        messages.success(request, f"🗑️ \"{sarlavha}\" posti o'chirildi!")
    return redirect('blog:boshqaruv_paneli')

