from django.shortcuts import render
from .models import Products
from datetime import datetime


def home_view(request):
    products = []
    current_month = datetime.now().month
    previous_month = current_month - 1
    if previous_month == 0:
        previous_month = 12
    for product in Products.objects.all():
        count = 0
        for stockitem in product.stockitems_set.all():
            count += stockitem.available_count
        if count > 5:
            count = "Много"
        else:
            if count <= 3:
                product.color = "red"
            count = "Мало"
        product.count = count
        on_sale = True
        for orderposition in product.orderpositions_set.all():
            if f".{previous_month}" in orderposition.order.order_date:
                on_sale = False
        
        if on_sale:
            product.price = int(product.price * 0.75)
        products.append(product)
    context = {"products": products}
    return render(request, "home.html", context)