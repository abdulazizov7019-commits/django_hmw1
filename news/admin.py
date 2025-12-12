from django.contrib import admin

# Register your models here.


from django.contrib import admin
from .models import Kategoriya, Yangilik

@admin.register(Kategoriya)
class KategoriyaAdmin(admin.ModelAdmin):
    list_display = ('nomi', 'slug')
    prepopulated_fields = {'slug': ('nomi',)}

@admin.register(Yangilik)
class YangilikAdmin(admin.ModelAdmin):
    list_display = ('sarlavha', 'kategoriya', 'nashr_sanasi')
    list_filter = ('kategoriya', 'nashr_sanasi')
    search_fields = ('sarlavha', 'kontent')
    prepopulated_fields = {'slug': ('sarlavha',)}
    fieldsets = (
        (None, {'fields': ('kategoriya', 'sarlavha', 'slug', 'rasm')}),
        ('Kontent', {'fields': ('qisqa_tavsif', 'kontent')}),
    )