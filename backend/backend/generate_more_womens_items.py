#!/usr/bin/env python
"""Generate more women's clothing items by creating variations"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product, ProductImage, ProductVariant
from django.utils.text import slugify
from decimal import Decimal
import random

print("\n" + "="*50)
print("Generating More Women's Clothing Items")
print("="*50 + "\n")

# Get existing women's products
existing_products = Product.objects.filter(category='women')
print(f"Found {existing_products.count()} existing women's products")

# Variations to create
variations = [
    {'suffix': 'Premium Edition', 'price_multiplier': 1.3},
    {'suffix': 'Deluxe', 'price_multiplier': 1.5},
    {'suffix': 'Classic', 'price_multiplier': 0.9},
    {'suffix': 'Vintage', 'price_multiplier': 1.2},
    {'suffix': 'Modern', 'price_multiplier': 1.1},
]

created_count = 0
target_count = 30

for product in existing_products:
    if Product.objects.filter(category='women').count() >= target_count:
        break
    
    for variation in variations:
        if Product.objects.filter(category='women').count() >= target_count:
            break
        
        # Create variation
        new_title = f"{product.title} - {variation['suffix']}"
        new_slug = slugify(f"{new_title}-{random.randint(1000, 9999)}")
        new_price = int(product.base_price_paise * variation['price_multiplier'])
        
        # Check if similar product exists
        if Product.objects.filter(slug=new_slug).exists():
            continue
        
        # Create new product
        new_product = Product.objects.create(
            title=new_title,
            slug=new_slug,
            description=product.description,
            category=product.category,
            sub_category=product.sub_category,
            brand=product.brand,
            base_price_paise=new_price,
            currency='INR',
            rating=product.rating + Decimal(str(random.uniform(-0.5, 0.5))),
            rating_count=random.randint(30, 200),
            tags=product.tags,
            is_featured=random.choice([True, False]),
            is_active=True,
        )
        
        # Copy images
        for img in product.images.all():
            ProductImage.objects.create(
                product=new_product,
                image_url=img.image_url,
                alt_text=f'{new_product.title} - Image',
                is_primary=img.is_primary,
                order=img.order
            )
        
        # Copy variants
        for idx, variant in enumerate(product.variants.all()):
            unique_sku = f'ZF-{new_product.id}-{variant.size}-{variant.color}-{idx}'.upper().replace(' ', '')
            ProductVariant.objects.create(
                product=new_product,
                size=variant.size,
                color=variant.color,
                color_hex=variant.color_hex,
                sku=unique_sku,
                price_paise=new_price,
                stock=random.randint(5, 20),
                is_active=True
            )
        
        created_count += 1
        print(f"  ✓ Created: {new_title}")

print("\n" + "="*50)
print(f"✓ Generation Complete!")
print(f"New products created: {created_count}")
print(f"Total women's products: {Product.objects.filter(category='women').count()}")
print("="*50 + "\n")
