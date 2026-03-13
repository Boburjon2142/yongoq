from django.db import models
from django.urls import reverse


class DiseaseCategory(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField()

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Disease categories"

    def __str__(self):
        return self.name


class Disease(models.Model):
    category = models.ForeignKey(DiseaseCategory, on_delete=models.CASCADE, related_name="diseases")
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    short_description = models.TextField()
    symptoms = models.TextField()
    supportive_usage = models.TextField()
    warning_notes = models.TextField()
    when_to_see_doctor = models.TextField()
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("diseases:detail", kwargs={"slug": self.slug})
