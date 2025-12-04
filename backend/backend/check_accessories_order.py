#!/usr/bin/env python
"""Check accessories order and images"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product

print("\n" + "="*70)
print("Accessories Order (First 10 by newest)")
print("="*70)

accessories = Product.objects.filter(category='accessories').order_by('-created_at')[:10]

for idx, product in enumerate(accessories, 1):
    first_image = product.images.first()
    image_url = first_image.image_url if first_image else "No image"
    print(f"{idx}. {product.title}")
    print(f"   Sub-category: {product.sub_category}")
    print(f"   Image: {image_url[:80]}...")
    print()
