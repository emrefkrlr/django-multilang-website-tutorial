# Django Multi-Language Website Tutorial 🇨🇭 🌍

Bu repo, Django 6.0+ kullanarak SEO dostu, Docker tabanlı ve çok dilli (DE, EN, FR, IT) bir web sitesinin nasıl inşa edileceğini adım adım anlatan profesyonel bir rehberdir.

## 🚀 Öne Çıkan Özellikler
* **Çok Dilli İçerik:** `django-modeltranslation` ile veritabanı seviyesinde çeviri.
* **SEO Dostu URL Yapısı:** Her dile özel slug desteği (Örn: `/de/blog/tipps` vs `/en/blog/tips`).
* **Akıllı SEO Yönlendirmesi:** Yanlış dildeki slug ile gelindiğinde otomatik 302 yönlendirmesi.
* **Dockerize Mimari:** PostgreSQL, Python 3.12 ve Gunicorn ile yayına hazır yapı.
* **Modern Auth:** Django Allauth ile özelleştirilmiş kayıt/giriş sayfaları.

---

## 🛠 1. Adım: Docker Kurulumu

Projenin her ortamda aynı çalışması için Docker kullanıyoruz.

**docker-compose.yml**
```yaml
services:
  db:
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=marketplace
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass

  web:
    build: .
    command: python manage.py runserver 0.0.0.0:8000
    volumes:
      - .:/app
    ports:
      - "8000:8000"
    environment:
      - DEBUG=1
    depends_on:
      - db
```

## 🌍 2. Adım: Çoklu Dil Yapılandırması (i18n & l10n)
Django'da çoklu dili aktif etmek için settings.py üzerinde şu ayarları yapmalısınız:

```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware', # KRİTİK: CommonMiddleware'in üstünde olmalı
    'django.middleware.common.CommonMiddleware',
    ...
]

LANGUAGE_CODE = 'de' # Varsayılan dil (İsviçre odağı için Almanca)

LANGUAGES = [
    ('de', _('German')),
    ('en', _('English')),
    ('fr', _('French')),
    ('it', _('Italian')),
]

LOCALE_PATHS = [ BASE_DIR / 'locale' ]

```

## 📝 3. Adım: Veritabanı Çevirileri (Model Translation)
Modellerdeki alanları çevirmek için django-modeltranslation kullanıyoruz.

**translation.py**
```python
from modeltranslation.translator import register, TranslationOptions
from .models import Post

@register(Post)
class PostTranslationOptions(TranslationOptions):
    fields = ('title', 'content', 'slug') # Bu alanlar veritabanında her dil için çoğaltılır

```

## 🧠 4. Adım: Akıllı SEO Yönlendirmesi (Smart Slug)
Çok dilli sitelerde en büyük sorun 404 hatalarıdır. Bir kullanıcı İngilizce slug ile Almanca URL'ye gelirse, sistem onu bulmalı ve doğru adrese yönlendirmelidir.

**views.py**
```python
def blog_detail(request, slug):
    # Tüm dil sütunlarında esnek arama yap
    post = get_object_or_404(
        Post, 
        Q(slug_de=slug) | Q(slug_en=slug) | Q(slug_fr=slug) | Q(slug_it=slug),
        is_published=True
    )

    # Eğer mevcut dilin slug'ı URL'deki ile eşleşmiyorsa, doğruya yönlendir
    if slug != post.slug:
        return redirect('blog_detail', slug=post.slug)

    return render(request, 'marketplace/blog_detail.html', {'post': post})
```

## 🎨 5. Adım: Şablonlarda (Template) Dil Yönetimi
Kullanıcıyı doğru dile yönlendirmek için linkleri şu şekilde kurgulamalıyız:
```HTML
{% get_available_languages as LANGUAGES %}
{% for lang_code, lang_name in LANGUAGES %}
    <a href="/{{ lang_code }}/blog/{{ post.slug }}/">
        {{ lang_name }}
    </a>
{% endfor %}
```

## 📧 6. Adım: E-posta ve Kimlik Doğrulama
Geliştirme aşamasında **ConnectionRefused** hatası almamak için e-postaları terminale yönlendirin:

```python
# settings.py
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

## 🌍 7. Adım: Çeviri Dosyalarını Oluşturma ve Derleme
Kod içerisinde kullandığınız metinlerin ({% trans %} veya gettext) çevrilebilir hale gelmesi için şu adımları izlemelisiniz:

### 1. Mesaj Dosyalarını Oluşturma (Extracting Messages)
Aşağıdaki komut, projenizdeki tüm çevrilebilir metinleri tarar ve belirttiğiniz diller için .po uzantılı çeviri dosyaları oluşturur.

```bash
docker-compose exec web python manage.py makemessages -l en -l de -l fr -l it
```

- **Ne işe yarar?**
locale/ klasörü altında her dil için bir klasör ve içinde metinlerin listesini içeren bir dosya oluşturur. Siz bu dosyalarda "msgid" (kaynak metin) karşısına "msgstr" (çeviri) kısmını yazarsınız.


### 2. Mesajları Derleme (Compiling Messages)
Çevirileri .po dosyalarına yazdıktan sonra, Django'nun bu çevirileri hızlıca okuyabilmesi için onları makine diline (.mo) dönüştürmeniz gerekir.

```bash
docker-compose exec web python manage.py compilemessages
```

- **Ne işe yarar?** 
Yazdığınız çevirileri sisteme kaydeder. Bu komutu çalıştırmazsanız, yaptığınız çeviriler sitede görünmez.