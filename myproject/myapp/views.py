from django.shortcuts import render
from django.http import HttpResponse

from .models import Product

# Create your views here.
def index(request):
    products = Product.objects.all()  # Retrieve all products from the database
    context = {
        'products': products
    }
    return render(request, 'products/index.html', context)  # Pass the products to the template for rendering