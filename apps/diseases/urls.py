from django.urls import path

from .views import DiseaseCategoryListView, DiseaseDetailView


app_name = "diseases"

urlpatterns = [
    path("", DiseaseCategoryListView.as_view(), name="category_list"),
    path("<slug:slug>/", DiseaseDetailView.as_view(), name="detail"),
]
