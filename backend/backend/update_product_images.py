#!/usr/bin/env python
"""Update product images to use diverse fashion images"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product, ProductImage

print("\n" + "="*50)
print("Updating Product Images with Diverse Fashion Photos")
print("="*50 + "\n")

# Diverse fashion images from Unsplash
fashion_images = [
    # Dresses
    [
        'https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=800',
        'https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=800',
        'https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1539008835657-9e8e9680c956?w=800',
        'https://images.unsplash.com/photo-1585487000160-6ebcfceb0d03?w=800',
        'https://images.unsplash.com/photo-1612423284934-2850a4ea6b0f?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=800',
        'https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?w=800',
        'https://images.unsplash.com/photo-1591369822096-ffd140ec948f?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=800',
        'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=800',
        'https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1583496661160-fb5886a0aaaa?w=800',
        'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=800',
        'https://images.unsplash.com/photo-1550639525-c97d455acf70?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=800',
        'https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=800',
        'https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1612423284934-2850a4ea6b0f?w=800',
        'https://images.unsplash.com/photo-1585487000160-6ebcfceb0d03?w=800',
        'https://images.unsplash.com/photo-1539008835657-9e8e9680c956?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1591369822096-ffd140ec948f?w=800',
        'https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?w=800',
        'https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?w=800',
        'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=800',
        'https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=800',
    ],
    [
        'https://images.unsplash.com/photo-1550639525-c97d455acf70?w=800',
        'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=800',
        'https://images.unsplash.com/photo-1583496661160-fb5886a0aaaa?w=800',
    ],
]

# Get all women's products that are variations (not original DummyJSON products)
variation_products = Product.objects.filter(
    category='women',
    dummyjson_id__isnull=True
).order_by('id')

print(f"Found {variation_products.count()} variation products to update")

updated_count = 0
for idx, product in enumerate(variation_products):
    # Get image set for this product
    image_set = fashion_images[idx % len(fashion_images)]
    
    # Delete existing images
    product.images.all().delete()
    
    # Add new diverse images
    for img_idx, img_url in enumerate(image_set):
        ProductImage.objects.create(
            product=product,
            image_url=img_url,
            alt_text=f'{product.title} - Image {img_idx + 1}',
            is_primary=(img_idx == 0),
            order=img_idx
        )
    
    updated_count += 1
    print(f"  ✓ Updated: {product.title}")

print("\n" + "="*50)
print(f"✓ Update Complete!")
print(f"Updated {updated_count} products with diverse images")
print("="*50 + "\n")
