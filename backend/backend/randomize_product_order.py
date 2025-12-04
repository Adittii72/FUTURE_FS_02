#!/usr/bin/env python
"""Randomize product order by updating created_at timestamps"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product
from django.utils import timezone
from datetime import timedelta
import random

print("\n" + "="*50)
print("Randomizing Product Order")
print("="*50 + "\n")

# Get all accessories
accessories = Product.objects.filter(category='accessories').order_by('id')
print(f"Found {accessories.count()} accessories to randomize")

# Create random timestamps over the past 90 days
now = timezone.now()
updated_count = 0

for product in accessories:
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

# Show sample of new order
print("\n" + "="*50)
print("Sample of New Order (first 10):")
print("="*50)
sample = Product.objects.filter(category='accessories').order_by('-created_at')[:10]
for idx, p in enumerate(sample, 1):
    print(f"{idx}. {p.title} ({p.sub_category})")

print("\n" + "="*50)
print("✓ Randomization Complete!")
print("="*50 + "\n")
