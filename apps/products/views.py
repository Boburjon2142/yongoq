from django.views.generic import DetailView, TemplateView

from .models import DosageGuide, Product


class ProductDetailView(DetailView):
    model = Product
    template_name = "products/product_detail.html"
    context_object_name = "product"


class DosageGuideView(TemplateView):
    template_name = "products/dosage_guides.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["adult_guides"] = DosageGuide.objects.filter(audience_type=DosageGuide.ADULT)
        context["child_guides"] = DosageGuide.objects.filter(audience_type=DosageGuide.CHILD)
        return context
