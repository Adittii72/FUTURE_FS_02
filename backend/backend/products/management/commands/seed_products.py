import json
from django.core.management.base import BaseCommand
from products.models import Product, ProductImage, ProductVariant


class Command(BaseCommand):
    help = 'Seed database with sample products'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding products...')
        
        # Load sample data
        import os
        from django.conf import settings
        
        # Get the path to seed_data directory
        seed_file = os.path.join(settings.BASE_DIR.parent, 'seed_data', 'sampleProducts.json')
        
        with open(seed_file, 'r') as f:
            products_data = json.load(f)
        
        for product_data in products_data:
            # Create product
            product, created = Product.objects.get_or_create(
                title=product_data['title'],
                defaults={
                    'description': product_data['description'],
                    'category': product_data['category'],
                    'base_price_paise': product_data['price'],
                    'rating': product_data['rating'],
                    'tags': product_data['tags'],
                    'is_featured': product_data['is_featured'],
                }
            )
            
            if created:
                self.stdout.write(f'Created product: {product.title}')
                
                # Create images
                for idx, image_url in enumerate(product_data['images']):
                    ProductImage.objects.create(
                        product=product,
                        image_url=image_url,
                        is_primary=(idx == 0),
                        order=idx
                    )
                
                # Create variants
                for size in product_data['sizes']:
                    for color_data in product_data['colors']:
                        variant_key = f"{size}_{color_data['name']}"
                        stock = product_data['stock_by_variant'].get(variant_key, 0)
                        
                        ProductVariant.objects.create(
                            product=product,
                            size=size,
                            color=color_data['name'],
                            color_hex=color_data['hex'],
                            sku=f"{product.id}-{size}-{color_data['name']}".upper(),
                            price_paise=product_data['price'],
                            stock=stock
                        )
            else:
                self.stdout.write(f'Product already exists: {product.title}')
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded products!'))
