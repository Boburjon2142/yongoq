from django.urls import path

from .views import PharmacyDetailView, PharmacyListView


app_name = "pharmacies"

urlpatterns = [
    path("", PharmacyListView.as_view(), name="list"),
    path("<slug:slug>/", PharmacyDetailView.as_view(), name="detail"),
]
