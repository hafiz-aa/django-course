from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=200, null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()

# This is a string representation of the Product object
    def __str__(self):
        return (f"ID: {self.id} - Name: {self.name} - Description: {self.description} - Price: Rp{self.price} - Quantity: {self.quantity}")

