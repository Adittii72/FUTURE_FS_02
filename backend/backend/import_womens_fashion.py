#!/usr/bin/env python
"""Import only women's fashion products from DummyJSON"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.core.management import call_command

# Women's fashion categories to import
# Women = Clothing only (dresses, tops)
# Accessories = Shoes, bags, jewellery, perfumes, beauty
categories = [
    'womens-dresses',
    'tops',
    'womens-shoes', 
    'womens-bags',
    'womens-jewellery',
    'sunglasses',
    'beauty',
    'fragrances',
]

print("\n" + "="*50)
print("Importing Women's Fashion from DummyJSON")
print("="*50 + "\n")

total_imported = 0

for category in categories:
    print(f"\n📦 Fetching category: {category}")
    print("-" * 40)
    
    # Fetch products from this specific category
    import requests
    import time
    from decimal import Decimal
    from django.utils.text import slugify
    from products.models import Product, ProductImage, ProductVariant
    from django.conf import settings
    import random
    
    try:
        url = f'https://dummyjson.com/products/category/{category}'
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        products = data.get('products', [])
        print(f"Found {len(products)} products")
        
        # Import each product using the management command logic
        from products.management.commands.import_dummyjson import Command
        cmd = Command()
        
        usd_to_inr = getattr(settings, 'USD_TO_INR', 82.0)
        
        for product_data in products:
            try:
                result = cmd.import_product(product_data, usd_to_inr, force=False)
                if result:
                    total_imported += 1
                    print(f"  ✓ {product_data.get('title')}")
                time.sleep(0.2)  # Polite delay
            except Exception as e:
                print(f"  ✗ Error: {product_data.get('title')} - {str(e)}")
                continue
                
    except Exception as e:
        print(f"  ✗ Failed to fetch category: {str(e)}")
        continue

print("\n" + "="*50)
print(f"✓ Import Complete!")
print(f"Total products imported: {total_imported}")
print("="*50 + "\n")

# Show statistics
from products.models import Product
print("=== Final Statistics ===")
print(f"Total Products: {Product.objects.count()}")
print(f"Women Category: {Product.objects.filter(category='women').count()}")
print(f"Accessories Category: {Product.objects.filter(category='accessories').count()}")
