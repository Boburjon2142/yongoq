from django.urls import path

from .views import (
    AboutView,
    CompositionView,
    FAQView,
    LeafletView,
    PrivacyView,
    RecommendationsView,
    StorageView,
    TermsView,
)


app_name = "pages"

urlpatterns = [
    path("mahsulot-haqida/", AboutView.as_view(), name="about"),
    path("tarkibi/", CompositionView.as_view(), name="composition"),
    path("saqlash-sharoiti/", StorageView.as_view(), name="storage"),
    path("savol-javob/", FAQView.as_view(), name="faq"),
    path("tavsiyalar/", RecommendationsView.as_view(), name="recommendations"),
    path("maxfiylik-siyosati/", PrivacyView.as_view(), name="privacy"),
    path("foydalanish-shartlari/", TermsView.as_view(), name="terms"),
    path("yuklab-olish-varaqasi/", LeafletView.as_view(), name="product_leaflet"),
]
