from django.views.generic import DetailView, ListView

from .models import Disease, DiseaseCategory


class DiseaseCategoryListView(ListView):
    model = DiseaseCategory
    template_name = "diseases/category_list.html"
    context_object_name = "categories"

    def get_queryset(self):
        return DiseaseCategory.objects.prefetch_related("diseases")


class DiseaseDetailView(DetailView):
    model = Disease
    template_name = "diseases/disease_detail.html"
    context_object_name = "disease"

    def get_queryset(self):
        return Disease.objects.select_related("category").filter(is_published=True)
