from django.core.validators import MinValueValidator
from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Recommendation(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    priority = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["priority", "title"]

    def __str__(self):
        return self.title


class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.question


class SiteSetting(models.Model):
    site_name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to="branding/", blank=True, null=True)
    hero_title = models.CharField(max_length=255)
    hero_subtitle = models.TextField()
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    address = models.CharField(max_length=255)
    facebook_url = models.URLField(blank=True)
    telegram_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    footer_note = models.TextField(blank=True)

    def __str__(self):
        return self.site_name

    class Meta:
        verbose_name = "Site setting"
        verbose_name_plural = "Site settings"
