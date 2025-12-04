from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from accounts.models import User


class Product(models.Model):
    """Main Product model"""
    CATEGORY_CHOICES = [
        ('women', 'Women'),
        ('accessories', 'Accessories'),
    ]

    # Core fields
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=300, blank=True, null=True)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    sub_category = models.CharField(max_length=100, blank=True)
    brand = models.CharField(max_length=100, blank=True)
    
    # Pricing
    base_price_paise = models.IntegerField(help_text="Price in paise (1 INR = 100 paise)")
    currency = models.CharField(max_length=3, default='INR')
    
    # Rating & reviews
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    rating_count = models.IntegerField(default=0)
    
    # Metadata
    tags = models.JSONField(default=list, blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    # DummyJSON integration
    dummyjson_id = models.IntegerField(null=True, blank=True, unique=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['category', 'is_active']),
            models.Index(fields=['is_featured', 'is_active']),
        ]

    def __str__(self):
        return self.title

    @property
    def price(self):
        """Return price in INR"""
        return self.base_price_paise / 100.0

    def get_stock_status(self):
        """Get overall stock status"""
        total_stock = sum(v.stock for v in self.variants.all())
        if total_stock == 0:
            return 'out_of_stock'
        elif total_stock <= 5:
            return 'low_stock'
        return 'in_stock'


class ProductImage(models.Model):
    """Product images"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image_url = models.URLField(max_length=500)
    alt_text = models.CharField(max_length=255, blank=True)
    is_primary = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"Image for {self.product.title}"


class ProductVariant(models.Model):
    """Product variants (size/color combinations)"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    size = models.CharField(max_length=10)
    color = models.CharField(max_length=50)
    color_hex = models.CharField(max_length=7, blank=True)
    sku = models.CharField(max_length=100, unique=True)
    price_paise = models.IntegerField(help_text="Variant price in paise")
    stock = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ['product', 'size', 'color']
        indexes = [
            models.Index(fields=['product', 'is_active']),
        ]

    def __str__(self):
        return f"{self.product.title} - {self.size}/{self.color}"

    @property
    def price(self):
        """Return price in INR"""
        return self.price_paise / 100.0

    @property
    def stock_status(self):
        if self.stock == 0:
            return 'out_of_stock'
        elif self.stock <= 5:
            return 'low_stock'
        return 'in_stock'


class Review(models.Model):
    """Product reviews"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    title = models.CharField(max_length=255, blank=True)
    comment = models.TextField()
    is_verified_purchase = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['product', 'user']

    def __str__(self):
        return f"Review by {self.user.email} for {self.product.title}"
