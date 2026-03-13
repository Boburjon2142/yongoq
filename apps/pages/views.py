from django.views.generic import TemplateView

from apps.core.models import FAQ, Recommendation
from apps.products.models import Product


class FAQView(TemplateView):
    template_name = "pages/faq.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["faqs"] = FAQ.objects.filter(is_active=True)
        return context


class RecommendationsView(TemplateView):
    template_name = "pages/recommendations.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["recommendations"] = Recommendation.objects.filter(is_active=True)
        return context


class AboutView(TemplateView):
    template_name = "pages/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["product"] = Product.objects.filter(is_active=True).first()
        return context


class CompositionView(AboutView):
    template_name = "pages/composition.html"


class StorageView(AboutView):
    template_name = "pages/storage.html"


class PrivacyView(TemplateView):
    template_name = "pages/privacy.html"


class TermsView(TemplateView):
    template_name = "pages/terms.html"


class LeafletView(AboutView):
    template_name = "pages/leaflet.html"
