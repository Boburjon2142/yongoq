from django.contrib import admin

from .models import DosageGuide, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("name", "short_description", "full_description")
    prepopulated_fields = {"slug": ("name",)}
    fieldsets = (
        ("Asosiy", {"fields": ("name", "slug", "image", "is_active")}),
        ("Tavsif", {"fields": ("short_description", "full_description")}),
        ("Qo'llash", {"fields": ("benefits", "composition", "usage_notes", "precautions", "storage_conditions")}),
    )


@admin.register(DosageGuide)
class DosageGuideAdmin(admin.ModelAdmin):
    list_display = ("title", "audience_type", "frequency")
    list_filter = ("audience_type",)
    search_fields = ("title", "description", "notes", "caution")
