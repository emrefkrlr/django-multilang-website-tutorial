from django.core.management.base import BaseCommand
from marketplace.models import Canton, Category

class Command(BaseCommand):
    help = 'İsviçre kantonlarını ve kategorileri yükler'

    def handle(self, *args, **kwargs):
        # 1. Kantonlar (Almanca, Fransızca, İtalyanca İsimleri ile)
        cantons = [
            {'code': 'ZH', 'name_de': 'Zürich', 'name_en': 'Zurich', 'name_fr': 'Zurich', 'name_it': 'Zurigo'},
            {'code': 'BE', 'name_de': 'Bern', 'name_en': 'Berne', 'name_fr': 'Berne', 'name_it': 'Berna'},
            {'code': 'GE', 'name_de': 'Genf', 'name_en': 'Geneva', 'name_fr': 'Genève', 'name_it': 'Ginevra'},
            {'code': 'BS', 'name_de': 'Basel-Stadt', 'name_en': 'Basle-City', 'name_fr': 'Bâle-Ville', 'name_it': 'Basilea Città'},
        ]

        for c in cantons:
            obj, created = Canton.objects.update_or_create(
                code=c['code'],
                defaults={
                    'name_de': c['name_de'],
                    'name_en': c['name_en'],
                    'name_fr': c['name_fr'],
                    'name_it': c['name_it'],
                }
            )
            self.stdout.write(f"Canton {obj.code} yüklendi.")

        # 2. Kategoriler
        categories = [
            {'name_de': 'Softwareentwicklung', 'name_en': 'Software Development', 'name_fr': 'Développement Logiciel', 'slug': 'software'},
            {'name_de': 'Hundeausführer', 'name_en': 'Dog Walker', 'name_fr': 'Promeneur de Chiens', 'slug': 'dog-walker'},
        ]

        for cat in categories:
            Category.objects.update_or_create(
                slug=cat['slug'],
                defaults={
                    'name_de': cat['name_de'],
                    'name_en': cat['name_en'],
                    'name_fr': cat['name_fr'],
                }
            )
        self.stdout.write(self.style.SUCCESS('Tüm veriler başarıyla yüklendi!'))