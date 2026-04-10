from django.contrib import admin
from .models import Kategoriya, Teg, Post, Izoh


@admin.register(Kategoriya)
class KategoriyaAdmin(admin.ModelAdmin):
    list_display = ['nomi', 'slug']
    prepopulated_fields = {'slug': ('nomi',)}
    search_fields = ['nomi']


@admin.register(Teg)
class TegAdmin(admin.ModelAdmin):
    list_display = ['nomi', 'slug']
    prepopulated_fields = {'slug': ('nomi',)}
    search_fields = ['nomi']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = [
        'sarlavha', 'muallif', 'kategoriya',
        'tasdiqlangan', 'tavsiya_qilingan',
        'korishlar_soni', 'yaratilgan_sana'
    ]
    list_filter = ['tasdiqlangan', 'tavsiya_qilingan', 'kategoriya', 'yaratilgan_sana']
    search_fields = ['sarlavha', 'matn']
    # prepopulated_fields olib tashlandi — list_editable bilan conflict beradi
    # va o'zbekcha matn uchun slug avtomatik generatsiya qilinadi
    list_editable = ['tasdiqlangan', 'tavsiya_qilingan']
    date_hierarchy = 'yaratilgan_sana'
    readonly_fields = ['slug', 'korishlar_soni', 'yaratilgan_sana', 'yangilangan_sana']
    list_per_page = 20
    actions = ['postlarni_tasdiqlash', 'postlarni_rad_etish', 'postlarni_tavsiya_qilish']

    fieldsets = (
        ('Post ma\'lumotlari', {
            'fields': ('sarlavha', 'slug', 'matn', 'rasm', 'kategoriya', 'teglar', 'muallif')
        }),
        ('Holat', {
            'fields': ('tasdiqlangan', 'tavsiya_qilingan')
        }),
        ('Statistika', {
            'fields': ('korishlar_soni', 'yaratilgan_sana', 'yangilangan_sana'),
            'classes': ('collapse',),
        }),
    )

    @admin.action(description="✅ Tanlangan postlarni tasdiqlash")
    def postlarni_tasdiqlash(self, request, queryset):
        yangilangan = queryset.update(tasdiqlangan=True)
        self.message_user(request, f"✅ {yangilangan} ta post tasdiqlandi.")

    @admin.action(description="❌ Tanlangan postlarni rad etish")
    def postlarni_rad_etish(self, request, queryset):
        yangilangan = queryset.update(tasdiqlangan=False)
        self.message_user(request, f"❌ {yangilangan} ta post rad etildi.")

    @admin.action(description="⭐ Tanlangan postlarni tavsiya qilish")
    def postlarni_tavsiya_qilish(self, request, queryset):
        yangilangan = queryset.update(tavsiya_qilingan=True)
        self.message_user(request, f"⭐ {yangilangan} ta post tavsiya qilindi.")


@admin.register(Izoh)
class IzohAdmin(admin.ModelAdmin):
    list_display = ['muallif', 'post', 'qisqa_matn', 'yaratilgan_sana']
    list_filter = ['yaratilgan_sana']
    search_fields = ['matn', 'muallif__username']
    list_per_page = 20

    @admin.display(description="Izoh matni")
    def qisqa_matn(self, obj):
        return obj.matn[:80] + '...' if len(obj.matn) > 80 else obj.matn
