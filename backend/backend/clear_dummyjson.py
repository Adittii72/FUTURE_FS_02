#!/usr/bin/env python
"""Clear DummyJSON products from database"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product

# Delete all DummyJSON products
dj_products = Product.objects.filter(dummyjson_id__isnull=False)
count = dj_products.count()
dj_products.delete()

print(f"\n✓ Deleted {count} DummyJSON products")
print(f"Remaining products: {Product.objects.count()}")
