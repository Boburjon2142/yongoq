from apps.core.models import FAQ, Recommendation, SiteSetting
from apps.products.models import Product


def site_context(request):
    return {
        "site_settings": SiteSetting.objects.first(),
        "header_product": Product.objects.filter(is_active=True).first(),
        "footer_faqs": FAQ.objects.filter(is_active=True).order_by("order")[:4],
        "footer_recommendations": Recommendation.objects.filter(is_active=True).order_by("priority")[:3],
    }
