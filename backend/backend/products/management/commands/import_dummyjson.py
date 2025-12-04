"""
Management command to import products from DummyJSON API
Usage: python manage.py import_dummyjson --limit=100 --skip=0
"""
import requests
import time
import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from django.conf import settings
from products.models import Product, ProductImage, ProductVariant


class Command(BaseCommand):
    help = 'Import products from DummyJSON API and enrich with fashion-specific data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--limit',
            type=int,
            default=100,
            help='Number of products to fetch per request'
        )
        parser.add_argument(
            '--skip',
            type=int,
            default=0,
            help='Number of products to skip (for pagination)'
        )
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force re-import even if product exists'
        )

    def handle(self, *args, **options):
        limit = options['limit']
        skip = options['skip']
        force = options['force']
        
        # Get USD to INR conversion rate from settings or use default
        usd_to_inr = getattr(settings, 'USD_TO_INR', 82.0)
        
        self.stdout.write(self.style.SUCCESS(f'Starting DummyJSON import...'))
        self.stdout.write(f'Limit: {limit}, Skip: {skip}, USD to INR: {usd_to_inr}')
        
        try:
            # Fetch products from DummyJSON
            url = f'https://dummyjson.com/products?limit={limit}&skip={skip}'
            self.stdout.write(f'Fetching from: {url}')
            
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            products = data.get('products', [])
            total = data.get('total', 0)
            
            self.stdout.write(f'Found {len(products)} products (Total available: {total})')
            
            imported_count = 0
            skipped_count = 0
            
            for product_data in products:
                try:
                    # Map and enrich product
                    result = self.import_product(product_data, usd_to_inr, force)
                    if result:
                        imported_count += 1
                    else:
                        skipped_count += 1
                    
                    # Polite delay to respect API
                    time.sleep(0.3)
                    
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'Error importing product {product_data.get("id")}: {str(e)}')
                    )
                    continue
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'\nImport complete! Imported: {imported_count}, Skipped: {skipped_count}'
                )
            )
            
        except requests.RequestException as e:
            self.stdout.write(self.style.ERROR(f'Failed to fetch from DummyJSON: {str(e)}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Unexpected error: {str(e)}'))

    def import_product(self, data, usd_to_inr, force=False):
        """Import and enrich a single product"""
        dummyjson_id = data.get('id')
        
        # Check if product already exists
        if not force and Product.objects.filter(dummyjson_id=dummyjson_id).exists():
            self.stdout.write(f'Product {dummyjson_id} already exists, skipping...')
            return False
        
        # Map category
        category, sub_category = self.map_category(data.get('category', ''))
        if not category:
            self.stdout.write(f'Product {dummyjson_id} category not mapped, skipping...')
            return False
        
        # Convert price to INR
        usd_price = float(data.get('price', 0))
        price_inr = round(usd_price * usd_to_inr, 2)
        price_paise = int(price_inr * 100)
        
        # Generate slug
        title = data.get('title', 'Product')
        slug = self.generate_unique_slug(title, dummyjson_id)
        
        # Determine tags
        tags = self.generate_tags(data)
        
        # Create or update product
        product, created = Product.objects.update_or_create(
            dummyjson_id=dummyjson_id,
            defaults={
                'title': title,
                'slug': slug,
                'description': data.get('description', ''),
                'category': category,
                'sub_category': sub_category,
                'brand': data.get('brand', 'ZeeFash'),
                'base_price_paise': price_paise,
                'currency': 'INR',
                'rating': Decimal(str(data.get('rating', 4.0))),
                'rating_count': data.get('stock', random.randint(50, 500)),
                'tags': tags,
                'is_featured': data.get('rating', 0) >= 4.5,
                'is_active': True,
            }
        )
        
        action = 'Created' if created else 'Updated'
        self.stdout.write(f'{action} product: {product.title} (ID: {product.id})')
        
        # Add images
        self.add_images(product, data)
        
        # Generate variants
        self.generate_variants(product, data, price_paise)
        
        return True

    def map_category(self, dummyjson_category):
        """Map DummyJSON category to ZeeFash categories - ONLY women's fashion items"""
        category_lower = dummyjson_category.lower()
        
        # WOMEN = Only clothing items (dresses, tops)
        women_clothing = {
            'womens-dresses': ('women', 'Dresses'),
            'tops': ('women', 'Tops'),
        }
        
        # ACCESSORIES = Shoes, bags, jewellery, perfumes, beauty
        women_accessories = {
            'womens-shoes': ('accessories', 'Shoes'),
            'womens-bags': ('accessories', 'Bags & Purses'),
            'womens-jewellery': ('accessories', 'Jewellery'),
            'sunglasses': ('accessories', 'Sunglasses'),
            'beauty': ('accessories', 'Beauty'),
            'fragrances': ('accessories', 'Perfumes'),
        }
        
        # Check exact category match
        if category_lower in women_clothing:
            return women_clothing[category_lower]
        
        if category_lower in women_accessories:
            return women_accessories[category_lower]
        
        # Skip everything else (watches, skin-care, men's items, electronics, etc.)
        return None, None

    def generate_unique_slug(self, title, product_id):
        """Generate a unique slug for the product"""
        base_slug = slugify(f'{title}-{product_id}')
        slug = base_slug
        counter = 1
        
        while Product.objects.filter(slug=slug).exists():
            slug = f'{base_slug}-{counter}'
            counter += 1
        
        return slug

    def generate_tags(self, data):
        """Generate tags based on product data"""
        tags = []
        
        # Rating-based tags
        rating = data.get('rating', 0)
        if rating >= 4.5:
            tags.append('bestseller')
        
        # Stock-based tags
        stock = data.get('stock', 0)
        if stock > 100:
            tags.append('popular')
        
        # Random new tag (30% chance)
        if random.random() < 0.3:
            tags.append('new')
        
        # Brand tag
        brand = data.get('brand', '')
        if brand:
            tags.append(brand.lower())
        
        return tags

    def add_images(self, product, data):
        """Add images to product"""
        # Clear existing images if updating
        product.images.all().delete()
        
        images = data.get('images', [])
        thumbnail = data.get('thumbnail')
        
        # Ensure we have at least the thumbnail
        if thumbnail and thumbnail not in images:
            images.insert(0, thumbnail)
        
        # If we have less than 3 images, add fallback images
        fallback_images = [
            'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=800',
            'https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=800',
            'https://images.unsplash.com/photo-1483985988355-763728e1935b?w=800',
        ]
        
        while len(images) < 3:
            images.append(fallback_images[len(images) % len(fallback_images)])
        
        # Create image records
        for idx, image_url in enumerate(images[:5]):  # Max 5 images
            ProductImage.objects.create(
                product=product,
                image_url=image_url,
                alt_text=f'{product.title} - Image {idx + 1}',
                is_primary=(idx == 0),
                order=idx
            )

    def generate_variants(self, product, data, base_price_paise):
        """Generate product variants with sizes and colors"""
        # Clear existing variants if updating
        product.variants.all().delete()
        
        # Determine sizes based on category
        if product.category == 'women':
            sizes = ['XS', 'S', 'M', 'L', 'XL']
        else:  # accessories
            sizes = ['One Size']
        
        # Generate colors deterministically based on product ID
        color_palette = [
            ('Black', '#000000'),
            ('White', '#FFFFFF'),
            ('Navy', '#000080'),
            ('Pink', '#FFC0CB'),
            ('Beige', '#F5F5DC'),
            ('Red', '#FF0000'),
            ('Grey', '#808080'),
        ]
        
        # Select 2-4 colors based on product ID
        random.seed(product.dummyjson_id)
        num_colors = random.randint(2, 4)
        colors = random.sample(color_palette, num_colors)
        
        # Get total stock from DummyJSON
        total_stock = data.get('stock', 50)
        
        # Calculate stock per variant
        total_variants = len(sizes) * len(colors)
        base_stock_per_variant = max(1, total_stock // total_variants)
        
        # Create variants
        for size in sizes:
            for color_name, color_hex in colors:
                # Add some randomness to stock
                variant_stock = base_stock_per_variant + random.randint(-2, 5)
                variant_stock = max(0, variant_stock)
                
                # SKU format: PRODUCT_ID-SIZE-COLOR
                sku = f'ZF-{product.dummyjson_id}-{size}-{color_name}'.upper().replace(' ', '')
                
                ProductVariant.objects.create(
                    product=product,
                    size=size,
                    color=color_name,
                    color_hex=color_hex,
                    sku=sku,
                    price_paise=base_price_paise,
                    stock=variant_stock,
                    is_active=True
                )
        
        # Reset random seed
        random.seed()
