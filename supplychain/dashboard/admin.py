from django.contrib import admin
from .models import Product, Supplier, Inventory, Order, SalesData

admin.site.register(Product)
admin.site.register(Supplier)
admin.site.register(Inventory)
admin.site.register(Order)
admin.site.register(SalesData)
