#!/usr/bin/env python
"""Fix accessory images with reliable CDN URLs"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product, ProductImage

print("\n" + "="*50)
print("Fixing Accessory Images")
print("="*50 + "\n")

# More reliable image URLs (using placeholder service as backup)
reliable_images = {
    'perfume': [
        'https://cdn.dummyjson.com/products/images/fragrances/Gucci%20Bloom%20Eau%20de/1.png',
        'https://cdn.dummyjson.com/products/images/fragrances/Chanel%20Coco%20Noir%20Eau%20De/1.png',
        'https://cdn.dummyjson.com/products/images/fragrances/Dior%20J\'adore/1.png',
    ],
}

# Get the Gucci Bloom Deluxe product
product = Product.objects.filter(title__icontains='Gucci Bloom Eau de - Deluxe').first()

if product:
    print(f"Updating: {product.title}")
    
    # Delete existing images
    product.images.all().delete()
    
    # Add reliable images
    for idx, img_url in enumerate(reliable_images['perfume']):
        ProductImage.objects.create(
            product=product,
            image_url=img_url,
            alt_text=f'{product.title} - Image {idx + 1}',
            is_primary=(idx == 0),
            order=idx
        )
    
    print(f"  ✓ Updated with {len(reliable_images['perfume'])} images")

print("\n" + "="*50)
print("✓ Fix Complete!")
print("="*50 + "\n")
