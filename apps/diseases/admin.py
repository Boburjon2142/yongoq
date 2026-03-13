from django.contrib import admin

from .models import Disease, DiseaseCategory


@admin.register(DiseaseCategory)
class DiseaseCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Disease)
class DiseaseAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_published")
    list_filter = ("category", "is_published")
    search_fields = ("name", "short_description", "symptoms")
    prepopulated_fields = {"slug": ("name",)}
