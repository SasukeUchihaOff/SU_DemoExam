from django.shortcuts import render, redirect
from .models import Products, Users
from datetime import datetime

def fill_user_info(request):
    if request.session.get("user_id"):
        user = Users.objects.get(id=request.session.get("user_id"))
        request.session["full_name"] = f"{user.second_name} {user.first_name} {user.last_name}"
        request.session["is_admin"] = user.role.id == 1
        request.session["is_manager"] = user.role.id == 2
        return request



def minimal_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        if Users.objects.filter(login=username):
            user = Users.objects.filter(login=username).first()
            request.session["user_id"] = user.id
            return redirect("home")
        return render(request,"login.html")
    return render(request, "login.html")



def home_view(request):
    request = fill_user_info(request)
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