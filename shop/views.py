from django.shortcuts import render
from .models import Products


def home_view(request):
    products = Products.object(all)
    context = {"products": products}
    return render(request, "home.html", context)