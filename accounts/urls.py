from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    path('royxatdan-otish/', views.royxatdan_otish, name='royxatdan_otish'),
    path('kirish/', views.maxsus_kirish, name='kirish'),
    path('chiqish/', auth_views.LogoutView.as_view(), name='chiqish'),
    path('profil/', views.profil, name='profil'),
]
