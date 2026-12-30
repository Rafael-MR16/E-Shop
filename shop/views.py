from django.shortcuts import render
from .models import Product


def product_list_asc(request):
  products = Product.objects.all().order_by("price")
  return render(request, "shop/product_list.html", {
    "products": products,
    "sort_label": "Цена по возрастанию",
  })

def product_list_desc(request):
  products = Product.objects.all().order_by("-price")
  return render(request, "shop/product_list.html", {
    "products": products,
    "sort_label": "Цена по убыванию",
  })
