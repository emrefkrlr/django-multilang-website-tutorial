from modeltranslation.translator import register, TranslationOptions
from .models import Canton, Category, JobPost

@register(Canton)
class CantonTO(TranslationOptions):
    fields = ('name',)

@register(Category)
class CategoryTO(TranslationOptions):
    fields = ('name',)

@register(JobPost)
class JobPostTO(TranslationOptions):
    fields = ('title', 'description')

from modeltranslation.translator import register, TranslationOptions
from .models import Post

@register(Post)
class PostTranslationOptions(TranslationOptions):
    fields = ('title', 'content', 'slug') # slug alanını buraya ekledik