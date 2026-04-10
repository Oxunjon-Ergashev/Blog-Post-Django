from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages
from .forms import RoyxatdanOtishForma


def royxatdan_otish(request):
    """Yangi foydalanuvchi ro'yxatdan o'tishi"""
    if request.user.is_authenticated:
        return redirect('blog:asosiy_sahifa')

    if request.method == 'POST':
        forma = RoyxatdanOtishForma(request.POST)
        if forma.is_valid():
            user = forma.save()
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.username}! Ro'yxatdan muvaffaqiyatli o'tdingiz.")
            return redirect('blog:asosiy_sahifa')
    else:
        forma = RoyxatdanOtishForma()

    return render(request, 'accounts/royxatdan_otish.html', {'forma': forma})


def maxsus_kirish(request):
    """Kirish sahifasi — admin bo'lsa boshqaruv paneliga, oddiy user bo'lsa bosh sahifaga"""
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('blog:boshqaruv_paneli')
        return redirect('blog:asosiy_sahifa')

    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Admin bo'lsa boshqaruv paneliga, oddiy user bo'lsa bosh sahifaga
            next_url = request.GET.get('next', '')
            if next_url:
                return redirect(next_url)
            if user.is_staff:
                messages.success(request, f"Xush kelibsiz, {user.username}! Boshqaruv paneliga yo'naltirildi.")
                return redirect('blog:boshqaruv_paneli')
            else:
                messages.success(request, f"Xush kelibsiz, {user.username}!")
                return redirect('blog:asosiy_sahifa')
        else:
            messages.error(request, "Foydalanuvchi nomi yoki parol noto'g'ri.")

    return render(request, 'accounts/kirish.html')


def profil(request):
    """Foydalanuvchi profili"""
    return render(request, 'accounts/profil.html')
