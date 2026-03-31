from django.contrib import admin
from .models import Product

# Register your models here.
admin.site.register(Product)  # Register the Product model to make it accessible in the Django admin interface

