from django.contrib import admin

from .models import Pharmacy, PharmacyInventory


@admin.register(Pharmacy)
class PharmacyAdmin(admin.ModelAdmin):
    list_display = ("name", "region", "city", "phone", "is_active")
    list_filter = ("region", "city", "is_active")
    search_fields = ("name", "address", "phone")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(PharmacyInventory)
class PharmacyInventoryAdmin(admin.ModelAdmin):
    list_display = ("pharmacy", "product", "is_available", "quantity_optional", "last_updated")
    list_filter = ("is_available", "pharmacy__region", "pharmacy__city")
    search_fields = ("pharmacy__name", "product__name")
