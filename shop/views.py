from django.shortcuts import render
from .models import Products


def home_view(request):
    products = []
    for product in Products.objects.all():
        count = 0
        for stockitem in product.stockitems_set.all():
            count += stockitem.available_count
        product.count = count
        products.append(product)
    context = {"products": products}
    return render(request, "home.html", context)