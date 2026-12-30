from django.urls import path
from . import views

app_name = "shop"

urlpatterns = [
  path("products/price-asc/", views.product_list_asc, name="product_list_asc"),
  path("products/price-desc/", views.product_list_desc, name="product_list_desc"),
]