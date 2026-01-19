from django.shortcuts import render, redirect, get_object_or_404
from django.utils.translation import get_language
from django.http import JsonResponse
from django.db.models import Q
from .models import JobPost, Category, Canton, Post
from .forms import JobPostForm

# 1. Ana Sayfa
def index(request):
    jobs = JobPost.objects.all().order_by('-created_at')
    
    canton_code = request.GET.get('canton')
    category_slug = request.GET.get('category')
    
    if canton_code:
        jobs = jobs.filter(canton__code=canton_code)
    
    if category_slug:
        jobs = jobs.filter(category__slug=category_slug)
        
    context = {
        'categories': Category.objects.all(),
        'cantons': Canton.objects.all(),
        'jobs': jobs,
        'selected_canton': canton_code,
        'selected_category': category_slug,
    }
    return render(request, 'marketplace/index.html', context)

# 2. İş İlanı Oluşturma
def create_job(request):
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            current_lang = get_language()
            
            # Aktif dile göre veriyi kaydet
            setattr(job, f'title_{current_lang}', form.cleaned_data['title'])
            setattr(job, f'description_{current_lang}', form.cleaned_data['description'])
            
            job.save()
            return redirect('index')
    else:
        form = JobPostForm()
    
    return render(request, 'marketplace/create_job.html', {'form': form})

# 3. İş İlanı Detayı
def job_detail(request, pk):
    job = get_object_or_404(JobPost, pk=pk)
    return render(request, 'marketplace/job_detail.html', {'job': job})

# 4. Arama / Autocomplete
def job_autocomplete(request):
    query = request.GET.get('term', '')
    results = []
    if query:
        current_lang = get_language()
        filter_field = f'title_{current_lang}__icontains'
        
        jobs = JobPost.objects.filter(**{filter_field: query})[:10]
        for job in jobs:
            results.append({
                'id': job.id,
                'label': job.title,
                'url': f"/{current_lang}/job/{job.id}/"
            })
    return JsonResponse(results, safe=False)

# 5. Blog Listesi
def blog_list(request):
    posts = Post.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'marketplace/blog_list.html', {'posts': posts})

# 6. Akıllı Blog Detayı (SEO ve Çok Dilli Uyumlu)
def blog_detail(request, slug):
    # Tüm dillerdeki slug alanlarında arama yap (404'ü engeller)
    post = get_object_or_404(
        Post, 
        Q(slug_de=slug) | Q(slug_en=slug) | Q(slug_fr=slug) | Q(slug_it=slug) | Q(slug=slug),
        is_published=True
    )

    # Mevcut aktif dilin slug'ını al
    # modeltranslation sayesinde post.slug o anki aktif dildeki (de/en/fr/it) slug'ı getirir
    correct_slug = post.slug 

    # SEO Yönlendirmesi: URL'deki slug yanlış dildeyse, doğru slug'a yönlendir (302)
    # Örn: /it/blog/en-slug/ -> /it/blog/it-slug/
    if slug != correct_slug:
        return redirect('blog_detail', slug=correct_slug)

    return render(request, 'marketplace/blog_detail.html', {'post': post})