#!/usr/bin/env python
"""Update accessory variation images to use diverse product images"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from products.models import Product, ProductImage

print("\n" + "="*50)
print("Updating Accessory Images with Diverse Photos")
print("="*50 + "\n")

# Diverse accessory images from Unsplash
accessory_images = {
    # Perfumes/Fragrances
    'perfume': [
        [
            'https://images.unsplash.com/photo-1541643600914-78b084683601?w=800',
            'https://images.unsplash.com/photo-1592945403244-b3fbafd7f539?w=800',
            'https://images.unsplash.com/photo-1563170351-be82bc888aa4?w=800',
        ],
        [
            'https://images.unsplash.com/photo-1588405748880-12d1d2a59d75?w=800',
            'https://images.unsplash.com/photo-1594035910387-fea47794261f?w=800',
            'https://images.unsplash.com/photo-1615634260167-c8cdede054de?w=800',
        ],
    ],
    # Shoes
    'shoes': [
        [
            'https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=800',
            'https://images.unsplash.com/photo-1560343090-f0409e92791a?w=800',
            'https://images.unsplash.com/photo-1533867617858-e7b97e060509?w=800',
        ],
        [
            'https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=800',
            'https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=800',
            'https://images.unsplash.com/photo-1549298916-b41d501d3772?w=800',
        ],
    ],
    # Bags
    'bags': [
        [
            'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=800',
            'https://images.unsplash.com/photo-1590874103328-eac38a683ce7?w=800',
            'https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=800',
        ],
        [
            'https://images.unsplash.com/photo-1591561954557-26941169b49e?w=800',
            'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=800',
            'https://images.unsplash.com/photo-1564422170194-896b89110ef8?w=800',
        ],
    ],
    # Jewellery
    'jewellery': [
        [
            'https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=800',
            'https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?w=800',
            'https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?w=800',
        ],
        [
            'https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=800',
            'https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=800',
            'https://images.unsplash.com/photo-1506630448388-4e683c67ddb0?w=800',
        ],
    ],
    # Sunglasses
    'sunglasses': [
        [
            'https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=800',
            'https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=800',
            'https://images.unsplash.com/photo-1473496169904-658ba7c44d8a?w=800',
        ],
        [
            'https://images.unsplash.com/photo-1577803645773-f96470509666?w=800',
            'https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=800',
            'https://images.unsplash.com/photo-1508296695146-257a814070b4?w=800',
        ],
    ],
    # Beauty/Makeup
    'beauty': [
        [
            'https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=800',
            'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=800',
            'https://images.unsplash.com/photo-1631214524020-7e18db7f7f11?w=800',
        ],
        [
            'https://images.unsplash.com/photo-1512496015851-a90fb38ba796?w=800',
            'https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=800',
            'https://images.unsplash.com/photo-1583241800698-c318e4b1e5b7?w=800',
        ],
    ],
}

# Get all accessories products that are variations (not original DummyJSON products)
variation_products = Product.objects.filter(
    category='accessories',
    dummyjson_id__isnull=True
).order_by('id')

print(f"Found {variation_products.count()} accessory variation products to update")

updated_count = 0
for product in variation_products:
    # Determine product type from sub_category or title
    title_lower = product.title.lower()
    sub_cat_lower = product.sub_category.lower() if product.sub_category else ''
    
    # Select appropriate image set
    if 'perfume' in title_lower or 'fragrance' in title_lower or 'eau de' in title_lower:
        image_set = accessory_images['perfume'][updated_count % 2]
    elif 'shoe' in title_lower or 'heel' in title_lower or 'slipper' in title_lower:
        image_set = accessory_images['shoes'][updated_count % 2]
    elif 'bag' in title_lower or 'handbag' in title_lower or 'purse' in title_lower:
        image_set = accessory_images['bags'][updated_count % 2]
    elif 'earring' in title_lower or 'jewellery' in title_lower or 'jewelry' in title_lower:
        image_set = accessory_images['jewellery'][updated_count % 2]
    elif 'sunglasses' in title_lower or 'glasses' in title_lower:
        image_set = accessory_images['sunglasses'][updated_count % 2]
    elif 'beauty' in sub_cat_lower or 'makeup' in title_lower or 'lipstick' in title_lower:
        image_set = accessory_images['beauty'][updated_count % 2]
    else:
        # Default to perfume images
        image_set = accessory_images['perfume'][updated_count % 2]
    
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
print(f"Updated {updated_count} accessory products with diverse images")
print("="*50 + "\n")
