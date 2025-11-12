from django.shortcuts import render
from .models import Product

def product_list(request):
    query = request.GET.get('q')
    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.all()
        return render(request, 'product_list.html', {'products': products})

# Create your views here.
def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'inventory/product_list.html', {'products': product})