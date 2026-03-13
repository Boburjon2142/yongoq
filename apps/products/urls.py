from django.urls import path

from .views import DosageGuideView, ProductDetailView


app_name = "products"

urlpatterns = [
    path("qollash-miqdori/", DosageGuideView.as_view(), name="dosage"),
    path("<slug:slug>/", ProductDetailView.as_view(), name="detail"),
]
