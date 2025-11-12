from django.contrib import admin
from .models import Product, Transaction


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'quantity', 'expiry date')
    search_fields = ('name',)
    list_filter = ('expiry_date', 'quantity')


admin.site.register(Product)
admin.site.register(Transaction)

# Register your models here.
