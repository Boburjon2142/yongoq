from django.db import models
from django.urls import reverse

from apps.core.models import TimeStampedModel


class Product(TimeStampedModel):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    short_description = models.TextField()
    full_description = models.TextField()
    benefits = models.TextField()
    composition = models.TextField()
    usage_notes = models.TextField()
    precautions = models.TextField()
    storage_conditions = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    image = models.ImageField(upload_to="products/", blank=True, null=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("products:detail", kwargs={"slug": self.slug})


class DosageGuide(models.Model):
    ADULT = "adult"
    CHILD = "child"
    AUDIENCE_CHOICES = (
        (ADULT, "Kattalar"),
        (CHILD, "Bolalar"),
    )

    audience_type = models.CharField(max_length=20, choices=AUDIENCE_CHOICES)
    title = models.CharField(max_length=255)
    description = models.TextField()
    frequency = models.CharField(max_length=255)
    notes = models.TextField()
    caution = models.TextField()

    class Meta:
        ordering = ["audience_type", "title"]

    def __str__(self):
        return f"{self.get_audience_type_display()} - {self.title}"
