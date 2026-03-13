from django.db import models
from django.urls import reverse

from apps.products.models import Product


class Pharmacy(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    region = models.CharField(max_length=120)
    city = models.CharField(max_length=120)
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=50)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["region", "city", "name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("pharmacies:detail", kwargs={"slug": self.slug})


class PharmacyInventory(models.Model):
    pharmacy = models.ForeignKey(Pharmacy, on_delete=models.CASCADE, related_name="inventory")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="inventory")
    is_available = models.BooleanField(default=True)
    quantity_optional = models.CharField(max_length=100, blank=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Pharmacy inventory"
        unique_together = ("pharmacy", "product")
        ordering = ["-is_available", "pharmacy__name"]

    def __str__(self):
        return f"{self.pharmacy.name} - {self.product.name}"
