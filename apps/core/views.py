from django.db.models import Q
from django.views.generic import TemplateView

from apps.core.models import FAQ, Recommendation, SiteSetting
from apps.diseases.models import Disease, DiseaseCategory
from apps.pharmacies.models import PharmacyInventory
from apps.products.models import DosageGuide, Product


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = Product.objects.filter(is_active=True).first()
        context.update(
            {
                "product": product,
                "site_setting": SiteSetting.objects.first(),
                "featured_diseases": Disease.objects.filter(is_published=True)[:3],
                "categories": DiseaseCategory.objects.all(),
                "dosage_guides": DosageGuide.objects.all(),
                "pharmacy_preview": PharmacyInventory.objects.select_related("pharmacy", "product")
                .filter(product=product)[:5],
                "recommendations": Recommendation.objects.filter(is_active=True)[:4],
                "faqs": FAQ.objects.filter(is_active=True)[:4],
            }
        )
        return context


class SearchView(TemplateView):
    template_name = "pages/search_results.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get("q", "").strip()
        context["query"] = query
        if query:
            context["products"] = Product.objects.filter(
                Q(name__icontains=query) | Q(short_description__icontains=query)
            )
            context["diseases"] = Disease.objects.filter(
                Q(name__icontains=query) | Q(short_description__icontains=query)
            )
            context["pharmacies"] = PharmacyInventory.objects.select_related("pharmacy", "product").filter(
                Q(pharmacy__name__icontains=query)
                | Q(pharmacy__city__icontains=query)
                | Q(pharmacy__region__icontains=query)
            )
        else:
            context["products"] = Product.objects.none()
            context["diseases"] = Disease.objects.none()
            context["pharmacies"] = PharmacyInventory.objects.none()
        return context
