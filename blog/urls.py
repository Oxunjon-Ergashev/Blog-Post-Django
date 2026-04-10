from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.asosiy_sahifa, name='asosiy_sahifa'),
    path('postlar/', views.postlar_royxati, name='postlar_royxati'),
    path('post/yaratish/', views.post_yaratish, name='post_yaratish'),
    path('mening-postlarim/', views.mening_postlarim, name='mening_postlarim'),
    path('post/<slug:slug>/', views.post_tafsiloti, name='post_tafsiloti'),
    path('post/<slug:slug>/tahrirlash/', views.post_tahrirlash, name='post_tahrirlash'),
    path('post/<slug:slug>/ochirish/', views.post_ochirish, name='post_ochirish'),
    path('kategoriya/<slug:slug>/', views.kategoriya_postlari, name='kategoriya_postlari'),
    path('teg/<slug:slug>/', views.teg_postlari, name='teg_postlari'),

    # Admin boshqaruv paneli (sayt ichida)
    path('boshqaruv/', views.boshqaruv_paneli, name='boshqaruv_paneli'),
    path('boshqaruv/tasdiqlash/<slug:slug>/', views.post_tasdiqlash, name='post_tasdiqlash'),
    path('boshqaruv/rad-etish/<slug:slug>/', views.post_rad_etish, name='post_rad_etish'),
    path('boshqaruv/tavsiya/<slug:slug>/', views.post_tavsiya, name='post_tavsiya'),
    path('boshqaruv/ochirish/<slug:slug>/', views.admin_post_ochirish, name='admin_post_ochirish'),
]
