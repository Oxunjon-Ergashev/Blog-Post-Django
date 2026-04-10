from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('akkauntlar/', include('accounts.urls')),
    path('', include('blog.urls')),
]

# Development rejimda media fayllarni xizmat qilish
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Admin panel sarlavhalarini o'zgartiris
admin.site.site_header = "Blog Boshqaruv Paneli"
admin.site.site_title = "Blog Admin"
admin.site.index_title = "Boshqaruv"
