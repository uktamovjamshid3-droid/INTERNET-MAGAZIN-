from django.contrib import admin
from .models import Product, Cart

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock')

@admin.register(Cart)
class Cart(admin.ModelAdmin):
    list_display = ('user', 'product', 'quantity') 