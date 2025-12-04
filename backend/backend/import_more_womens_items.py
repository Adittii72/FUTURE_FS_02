#!/usr/bin/env python
"""Import more women's clothing items to enable pagination"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.core.management import call_command
import requests
import time
from decimal import Decimal
from django.utils.text import slugify
from products.models import Product, ProductImage, ProductVariant
from django.conf import settings
import random

print("\n" + "="*50)
print("Importing MORE Women's Clothing Items")
print("="*50 + "\n")

# Fetch more items from each category by increasing limit
categories = [
    ('womens-dresses', 'women', 'Dresses'),
    ('tops', 'women', 'Tops'),
]

total_imported = 0

from products.management.commands.import_dummyjson import Command
cmd = Command()
usd_to_inr = getattr(settings, 'USD_TO_INR', 82.0)

for category_slug, zeefash_category, sub_category in categories:
    print(f"\n📦 Fetching category: {category_slug}")
    print("-" * 40)
    
    try:
        # Fetch ALL products from this category (no limit)
        url = f'https://dummyjson.com/products/category/{category_slug}?limit=100'
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        products = data.get('products', [])
        print(f"Found {len(products)} products")
        
        for product_data in products:
            try:
                # Check if already exists
                if Product.objects.filter(dummyjson_id=product_data.get('id')).exists():
                    print(f"  ⊘ {product_data.get('title')} (already exists)")
                    continue
                
                result = cmd.import_product(product_data, usd_to_inr, force=False)
                if result:
                    total_imported += 1
                    print(f"  ✓ {product_data.get('title')}")
                time.sleep(0.2)
            except Exception as e:
                print(f"  ✗ Error: {product_data.get('title')} - {str(e)}")
                continue
                
    except Exception as e:
        print(f"  ✗ Failed to fetch category: {str(e)}")
        continue

print("\n" + "="*50)
print(f"✓ Import Complete!")
print(f"New products imported: {total_imported}")
print("="*50 + "\n")

# Show statistics
from products.models import Product
print("=== Final Statistics ===")
print(f"Total Products: {Product.objects.count()}")
print(f"Women Category: {Product.objects.filter(category='women').count()}")
print(f"Accessories Category: {Product.objects.filter(category='accessories').count()}")
