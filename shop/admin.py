from django.contrib import admin
from .models import OrderPositions, Category, Sizes, Roles, Factory, Products, StockItems, Subcategory, Orders, Users

admin.site.register(Category)
admin.site.register(OrderPositions)
admin.site.register(Sizes)
admin.site.register(Roles)
admin.site.register(Factory)
admin.site.register(Products)
admin.site.register(StockItems)
admin.site.register(Subcategory)
admin.site.register(Orders)
admin.site.register(Users)