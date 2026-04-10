from django import forms
from .models import Post, Izoh


class PostForma(forms.ModelForm):
    """Yangi post yaratish yoki tahrirlash formasi"""

    class Meta:
        model = Post
        fields = ['sarlavha', 'matn', 'rasm', 'kategoriya', 'teglar']
        widgets = {
            'sarlavha': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Post sarlavhasini kiriting...',
            }),
            'matn': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 8,
                'placeholder': 'Post matnini yozing...',
            }),
            'rasm': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),
            'kategoriya': forms.Select(attrs={
                'class': 'form-select',
            }),
            'teglar': forms.CheckboxSelectMultiple(),
        }
        labels = {
            'sarlavha': 'Sarlavha',
            'matn': 'Matn',
            'rasm': 'Rasm',
            'kategoriya': 'Kategoriya',
            'teglar': 'Teglar',
        }


class IzohForma(forms.ModelForm):
    """Izoh qoldirish formasi"""

    class Meta:
        model = Izoh
        fields = ['matn']
        widgets = {
            'matn': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Izohingizni yozing...',
            }),
        }
        labels = {
            'matn': 'Izohingiz',
        }
