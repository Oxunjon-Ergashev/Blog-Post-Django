from .models import Kategoriya


def kategoriyalar(request):
    """Barcha sahifalarda kategoriyalar ro'yxatini ko'rsatish uchun context processor"""
    return {
        'barcha_kategoriyalar': Kategoriya.objects.all()
    }
