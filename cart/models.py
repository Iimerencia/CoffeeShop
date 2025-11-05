from django.db import models
from coffee.models import Coffee

class CartItem(models.Model):
    coffee = models.ForeignKey(Coffee, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.coffee.price * self.quantity

    def __str__(self):
        return f"{self.coffee.name} x {self.quantity}"

