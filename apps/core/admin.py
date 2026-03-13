from django.contrib import admin

from .models import FAQ, Recommendation, SiteSetting

admin.site.site_header = "Yongʻoq antiseptik platformasi boshqaruvi"
admin.site.site_title = "Yongʻoq antiseptik admin"
admin.site.index_title = "Kontent va ma'lumotlar boshqaruvi"


@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):
    list_display = ("title", "priority", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "content")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("question", "answer")


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Asosiy ma'lumotlar", {"fields": ("site_name", "logo", "hero_title", "hero_subtitle")}),
        ("Aloqa", {"fields": ("phone", "email", "address")}),
        ("Ijtimoiy tarmoqlar", {"fields": ("facebook_url", "telegram_url", "instagram_url")}),
        ("Footer", {"fields": ("footer_note",)}),
    )
