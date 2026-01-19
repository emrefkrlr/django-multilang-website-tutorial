from django.db import models

class Canton(models.Model):
    code = models.CharField(max_length=2, unique=True) # ZH, BE, GE
    name = models.CharField(max_length=100) # Çevrilecek

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100) # Çevrilecek
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "Categories"

class JobPost(models.Model):
    title = models.CharField(max_length=255) # Çevrilecek
    description = models.TextField() # Çevrilecek
    canton = models.ForeignKey(Canton, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    is_employer = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)



from django.db import models
from django.utils.text import slugify
from django.utils.translation import get_language
from django.urls import reverse
from django.utils import translation

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Başlık")
    # Slug alanını çok dilli yapacağımız için max_length'i biraz artıralım
    slug = models.SlugField(unique=True, blank=True, max_length=255)
    content = models.TextField(verbose_name="İçerik")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('blog_detail', kwargs={'slug': self.slug})

    # Mevcut get_url_for_language metodunu bununla değiştirin veya ekleyin
    @property
    def get_urls_dict(self):
        """Tüm dillerdeki URL'leri bir sözlük olarak döner"""
        urls = {}
        from django.utils import translation
        for lang_code, lang_name in settings.LANGUAGES:
            with translation.override(lang_code):
                urls[lang_code] = reverse('blog_detail', kwargs={'slug': self.slug})
        return urls

    def save(self, *args, **kwargs):
        """
        Her dil için ayrı slug oluşturur. 
        Modeltranslation sayesinde slug_tr, slug_en vb. alanlar mevcuttur.
        """
        # 1. Almanca Slug (Başlık doluysa ve slug henüz yoksa oluştur)
        if hasattr(self, 'title_de') and self.title_de and not getattr(self, 'slug_de', None):
            self.slug_de = slugify(self.title_de)
            
        # 2. İngilizce Slug
        if hasattr(self, 'title_en') and self.title_en and not getattr(self, 'slug_en', None):
            self.slug_en = slugify(self.title_en)
            
        # 3. Fransızca Slug
        if hasattr(self, 'title_fr') and self.title_fr and not getattr(self, 'slug_fr', None):
            self.slug_fr = slugify(self.title_fr)
            
        # 4. İtalyanca Slug
        if hasattr(self, 'title_it') and self.title_it and not getattr(self, 'slug_it', None):
            self.slug_it = slugify(self.title_it)
            
        # 5. Türkçe/Varsayılan Slug (Eğer hiçbiri yoksa ana slug'ı doldur)
        if not self.slug:
            # O an aktif olan dildeki başlığı kullanarak ana slug'ı doldurur
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)