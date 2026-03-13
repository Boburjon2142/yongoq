from django.contrib import admin

from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("full_name", "subject", "phone", "created_at", "is_resolved")
    list_filter = ("is_resolved", "created_at")
    search_fields = ("full_name", "subject", "phone", "email_optional", "message")
    readonly_fields = ("created_at",)
