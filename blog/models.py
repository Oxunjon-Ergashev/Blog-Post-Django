from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse
import itertools
import uuid


class Kategoriya(models.Model):
    """Post bo'limlari (kategoriyalar)"""
    nomi = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    slug = models.SlugField(max_length=100, unique=True, blank=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ['nomi']

    def __str__(self):
        return self.nomi

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.nomi, allow_unicode=True)
            if not base_slug:
                base_slug = f"kategoriya-{uuid.uuid4().hex[:8]}"
            self.slug = base_slug
            for i in itertools.count(1):
                if not Kategoriya.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                    break
                self.slug = f"{base_slug}-{i}"
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:kategoriya_postlari', kwargs={'slug': self.slug})


class Teg(models.Model):
    """Post teglari"""
    nomi = models.CharField(max_length=50, verbose_name="Teg nomi")
    slug = models.SlugField(max_length=50, unique=True, blank=True)

    class Meta:
        verbose_name = "Teg"
        verbose_name_plural = "Teglar"
        ordering = ['nomi']

    def __str__(self):
        return self.nomi

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.nomi, allow_unicode=True)
            if not base_slug:
                base_slug = f"teg-{uuid.uuid4().hex[:8]}"
            self.slug = base_slug
            for i in itertools.count(1):
                if not Teg.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                    break
                self.slug = f"{base_slug}-{i}"
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:teg_postlari', kwargs={'slug': self.slug})


class Post(models.Model):
    """Blog postlari"""
    sarlavha = models.CharField(max_length=200, verbose_name="Sarlavha")
    slug = models.SlugField(max_length=200, unique=True, blank=True, allow_unicode=True)
    matn = models.TextField(verbose_name="Matn")
    rasm = models.ImageField(upload_to='postlar/%Y/%m/', verbose_name="Rasm", blank=True, null=True)
    kategoriya = models.ForeignKey(
        Kategoriya,
        on_delete=models.SET_NULL,
        null=True,
        related_name='postlar',
        verbose_name="Kategoriya"
    )
    teglar = models.ManyToManyField(Teg, blank=True, related_name='postlar', verbose_name="Teglar")
    muallif = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='postlar',
        verbose_name="Muallif"
    )
    tasdiqlangan = models.BooleanField(default=False, verbose_name="Tasdiqlangan")
    tavsiya_qilingan = models.BooleanField(default=False, verbose_name="Tavsiya qilingan")
    korishlar_soni = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar soni")
    yaratilgan_sana = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")
    yangilangan_sana = models.DateTimeField(auto_now=True, verbose_name="Yangilangan sana")

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Postlar"
        ordering = ['-yaratilgan_sana']

    def __str__(self):
        return self.sarlavha

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.sarlavha, allow_unicode=True)
            if not base_slug:
                base_slug = f"post-{uuid.uuid4().hex[:8]}"
            self.slug = base_slug
            # Avval saqlash kerak (pk yo'q bo'lsa)
            for i in itertools.count(1):
                if not Post.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                    break
                self.slug = f"{base_slug}-{i}"
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:post_tafsiloti', kwargs={'slug': self.slug})

    @property
    def izohlar_soni(self):
        return self.izohlar.count()


class Izoh(models.Model):
    """Post izohlari"""
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='izohlar',
        verbose_name="Post"
    )
    muallif = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='izohlar',
        verbose_name="Muallif"
    )
    matn = models.TextField(verbose_name="Izoh matni")
    yaratilgan_sana = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")

    class Meta:
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"
        ordering = ['-yaratilgan_sana']

    def __str__(self):
        return f"{self.muallif.username} - {self.post.sarlavha[:30]}"
