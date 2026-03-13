from django.db import models


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=50)
    email_optional = models.EmailField(blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.subject}"
