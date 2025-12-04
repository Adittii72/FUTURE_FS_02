#!/usr/bin/env python
"""Check imported products"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product

print("\n=== Product Statistics ===")
print(f"Total Products: {Product.objects.count()}")
print(f"DummyJSON Products: {Product.objects.filter(dummyjson_id__isnull=False).count()}")
print(f"Women Category: {Product.objects.filter(category='women').count()}")
print(f"Accessories Category: {Product.objects.filter(category='accessories').count()}")
print(f"Active Products: {Product.objects.filter(is_active=True).count()}")

print("\n=== Sample DummyJSON Products ===")
dj_products = Product.objects.filter(dummyjson_id__isnull=False)[:5]
for p in dj_products:
    print(f"ID: {p.id}, DummyJSON ID: {p.dummyjson_id}, Title: {p.title}, Category: {p.category}, Price: ₹{p.price}")

print("\n=== Sample Old Products ===")
old_products = Product.objects.filter(dummyjson_id__isnull=True)[:5]
for p in old_products:
    print(f"ID: {p.id}, Title: {p.title}, Category: {p.category}, Price: ₹{p.price}")
