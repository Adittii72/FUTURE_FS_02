from django.db import models
from django.core.validators import MinValueValidator
from accounts.models import User
from products.models import ProductVariant


class Cart(models.Model):
    """Shopping cart"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Cart for {self.user.email}"

    @property
    def subtotal_paise(self):
        """Calculate subtotal in paise"""
        return sum(item.total_paise for item in self.items.all())

    @property
    def subtotal(self):
        """Calculate subtotal in INR"""
        return self.subtotal_paise / 100.0

    @property
    def item_count(self):
        """Total number of items"""
        return sum(item.quantity for item in self.items.all())


class CartItem(models.Model):
    """Cart items"""
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1, validators=[MinValueValidator(1)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['cart', 'variant']

    def __str__(self):
        return f"{self.quantity}x {self.variant}"

    @property
    def total_paise(self):
        """Calculate total price in paise"""
        return self.variant.price_paise * self.quantity

    @property
    def total(self):
        """Calculate total price in INR"""
        return self.total_paise / 100.0
