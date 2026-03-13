from django.urls import path

from .views import HomeView, SearchView


app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("qidiruv/", SearchView.as_view(), name="search"),
]
