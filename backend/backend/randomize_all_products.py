#!/usr/bin/env python
"""Randomize all product orders"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product
from django.utils import timezone
from datetime import timedelta
import random

print("\n" + "="*50)
print("Randomizing All Products")
print("="*50 + "\n")

# Get all products
all_products = Product.objects.all().order_by('id')
print(f"Found {all_products.count()} total products to randomize")

# Create random timestamps over the past 90 days
now = timezone.now()
updated_count = 0

for product in all_products:
    # Random days ago (0-90 days)
    days_ago = random.randint(0, 90)
    # Random hours (0-23)
    hours_ago = random.randint(0, 23)
    # Random minutes (0-59)
    minutes_ago = random.randint(0, 59)
    
    # Calculate new timestamp
    new_timestamp = now - timedelta(days=days_ago, hours=hours_ago, minutes=minutes_ago)
    
    # Update product
    product.created_at = new_timestamp
    product.save(update_fields=['created_at'])
    
    updated_count += 1

print(f"  ✓ Randomized {updated_count} products")

# Show sample of new order for each category
print("\n" + "="*50)
print("Women's Products (first 5):")
print("="*50)
women = Product.objects.filter(category='women').order_by('-created_at')[:5]
for idx, p in enumerate(women, 1):
    print(f"{idx}. {p.title}")

print("\n" + "="*50)
print("Accessories (first 5):")
print("="*50)
accessories = Product.objects.filter(category='accessories').order_by('-created_at')[:5]
for idx, p in enumerate(accessories, 1):
    print(f"{idx}. {p.title} ({p.sub_category})")

print("\n" + "="*50)
print("✓ Randomization Complete!")
print("="*50 + "\n")
