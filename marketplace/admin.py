from django.contrib import admin # Bunu ekledik
from modeltranslation.admin import TranslationAdmin
from .models import Post, JobPost, Category, Canton

@admin.register(Post)
class PostAdmin(TranslationAdmin):
    list_display = ('title', 'created_at', 'is_published')
    # Sadece settings.py LANGUAGES içindeki dilleri yazıyoruz:
    prepopulated_fields = {
        "slug_de": ("title_de",),
        "slug_en": ("title_en",),
        "slug_fr": ("title_fr",),
        "slug_it": ("title_it",),
    }