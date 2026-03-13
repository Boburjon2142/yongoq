from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = "weekly"

    def items(self):
        return [
            "core:home",
            "pages:faq",
            "pages:recommendations",
            "pages:product_leaflet",
            "products:detail",
            "diseases:category_list",
            "pharmacies:list",
            "contact:contact",
        ]

    def location(self, item):
        if item == "products:detail":
            return reverse(item, kwargs={"slug": "yongoq-bargi-antiseptigi"})
        return reverse(item)
