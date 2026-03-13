from django.db.models import Q
from django.views.generic import DetailView, ListView

from .models import Pharmacy, PharmacyInventory


class PharmacyListView(ListView):
    model = PharmacyInventory
    template_name = "pharmacies/pharmacy_list.html"
    context_object_name = "inventory"
    paginate_by = 12

    def get_queryset(self):
        queryset = PharmacyInventory.objects.select_related("pharmacy", "product")
        region = self.request.GET.get("region", "").strip()
        city = self.request.GET.get("city", "").strip()
        keyword = self.request.GET.get("keyword", "").strip()
        if region:
            queryset = queryset.filter(pharmacy__region__icontains=region)
        if city:
            queryset = queryset.filter(pharmacy__city__icontains=city)
        if keyword:
            queryset = queryset.filter(
                Q(pharmacy__name__icontains=keyword)
                | Q(pharmacy__address__icontains=keyword)
                | Q(product__name__icontains=keyword)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["regions"] = Pharmacy.objects.values_list("region", flat=True).distinct()
        context["cities"] = Pharmacy.objects.values_list("city", flat=True).distinct()
        context["filters"] = {
            "region": self.request.GET.get("region", ""),
            "city": self.request.GET.get("city", ""),
            "keyword": self.request.GET.get("keyword", ""),
        }
        return context


class PharmacyDetailView(DetailView):
    model = Pharmacy
    template_name = "pharmacies/pharmacy_detail.html"
    context_object_name = "pharmacy"

    def get_queryset(self):
        return Pharmacy.objects.prefetch_related("inventory__product").filter(is_active=True)
