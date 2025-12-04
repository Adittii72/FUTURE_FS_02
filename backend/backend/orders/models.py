from django.db import models
from django.core.validators import MinValueValidator
from accounts.models import User, Address
from products.models import ProductVariant
import uuid


class Order(models.Model):
    """Customer orders"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    SHIPPING_CHOICES = [
        ('standard', 'Standard'),
        ('express', 'Express'),
    ]

    order_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Pricing in paise
    subtotal_paise = models.IntegerField()
    tax_paise = models.IntegerField(default=0)
    shipping_paise = models.IntegerField(default=0)
    discount_paise = models.IntegerField(default=0)
    total_paise = models.IntegerField()
    
    # Shipping details
    shipping_method = models.CharField(max_length=20, choices=SHIPPING_CHOICES, default='standard')
    shipping_address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        related_name='shipping_orders'
    )
    billing_address = models.ForeignKey(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        related_name='billing_orders'
    )
    
    # Delivery
    estimated_delivery = models.DateField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    
    # Payment (simulated)
    payment_method = models.CharField(max_length=50, default='card')
    payment_status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('completed', 'Completed'), ('failed', 'Failed')],
        default='pending'
    )
    
    # Tracking
    tracking_number = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['order_id']),
        ]

    def __str__(self):
        return f"Order {self.order_id} - {self.user.email}"

    @property
    def subtotal(self):
        return self.subtotal_paise / 100.0

    @property
    def tax(self):
        return self.tax_paise / 100.0

    @property
    def shipping(self):
        return self.shipping_paise / 100.0

    @property
    def discount(self):
        return self.discount_paise / 100.0

    @property
    def total(self):
        return self.total_paise / 100.0


class OrderItem(models.Model):
    """Items in an order"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    variant = models.ForeignKey(ProductVariant, on_delete=models.SET_NULL, null=True)
    
    # Snapshot of product details at time of order
    product_title = models.CharField(max_length=255)
    product_size = models.CharField(max_length=10)
    product_color = models.CharField(max_length=50)
    
    quantity = models.IntegerField(validators=[MinValueValidator(1)])
    price_paise = models.IntegerField(help_text="Price per unit in paise at time of order")
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.quantity}x {self.product_title}"

    @property
    def price(self):
        return self.price_paise / 100.0

    @property
    def total_paise(self):
        return self.price_paise * self.quantity

    @property
    def total(self):
        return self.total_paise / 100.0
