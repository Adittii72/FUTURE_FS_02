# DummyJSON Integration Guide

## Overview

ZeeFash integrates with DummyJSON API to fetch and enrich product data. This document explains how the integration works, how to sync products, and how the data is transformed.

## Architecture

```
DummyJSON API → Django Management Command → Database (Products/Variants/Images) → REST API → Frontend
```

### Why Cache Locally?

1. **Reliability**: DummyJSON is a demo API and may be rate-limited or unavailable
2. **Performance**: Local database queries are much faster than external API calls
3. **Enrichment**: We add fashion-specific data (sizes, colors, variants, INR pricing)
4. **Consistency**: Stable product data across sessions

## Configuration

### Environment Variables

Add to your `.env` file:

```env
USD_TO_INR=82.0  # Conversion rate from USD to INR (default: 82.0)
```

## Data Transformation

### Category Mapping

DummyJSON categories are mapped to ZeeFash categories:

| DummyJSON Category | ZeeFash Category | Sub-Category |
|-------------------|------------------|--------------|
| women, tops, clothing, shirts, dresses | Women | Original category |
| accessories, jewellery, bags, watches | Accessories | Original category |
| beauty, fragrances | Accessories | Beauty |
| Others | Skipped | - |

**Note**: Only products mapped to "Women" or "Accessories" are imported.

### Price Conversion

```python
# DummyJSON price (USD-like)
dummy_price = 549

# Convert to INR
price_inr = round(dummy_price * USD_TO_INR, 2)  # 45018.00
price_paise = int(price_inr * 100)  # 4501800
```

### Variant Generation

Since DummyJSON lacks fashion variants, we generate them:

**For Women's Clothing:**
- Sizes: XS, S, M, L, XL
- Colors: 2-4 colors from palette (Black, White, Navy, Pink, Beige, Red, Grey)
- Stock: Distributed from DummyJSON stock across variants

**For Accessories:**
- Sizes: One Size
- Colors: 2-4 colors from palette
- Stock: Distributed from DummyJSON stock

**Example:**
```python
# DummyJSON: stock = 50
# Generated variants: 5 sizes × 3 colors = 15 variants
# Stock per variant: ~3-4 items (with randomness)
```

### Image Enrichment

- Uses DummyJSON images array
- Adds fallback images from Unsplash if < 3 images
- Creates ProductImage records with proper ordering
- Sets first image as primary

### Tags Generation

Tags are auto-generated based on:
- **bestseller**: rating >= 4.5
- **popular**: stock > 100
- **new**: 30% random chance
- **brand**: brand name (lowercase)

### Slug Generation

Format: `{title}-{id}` (URL-safe, unique)

Example: `"Classic Cotton Tee"` → `"classic-cotton-tee-123"`

## Usage

### 1. Run Migration

```bash
cd backend/backend
python manage.py migrate products
```

### 2. Import Products

**Basic import (100 products):**
```bash
python manage.py import_dummyjson
```

**Custom limit and skip:**
```bash
python manage.py import_dummyjson --limit=50 --skip=0
```

**Force re-import (update existing):**
```bash
python manage.py import_dummyjson --limit=100 --force
```

**Import multiple pages:**
```bash
# Page 1
python manage.py import_dummyjson --limit=30 --skip=0

# Page 2
python manage.py import_dummyjson --limit=30 --skip=30

# Page 3
python manage.py import_dummyjson --limit=30 --skip=60
```

### 3. Verify Import

```bash
python manage.py shell
```

```python
from products.models import Product, ProductVariant

# Check product count
print(f"Total products: {Product.objects.count()}")
print(f"Women: {Product.objects.filter(category='women').count()}")
print(f"Accessories: {Product.objects.filter(category='accessories').count()}")

# Check a product
product = Product.objects.first()
print(f"Title: {product.title}")
print(f"Price: ₹{product.price}")
print(f"Variants: {product.variants.count()}")
print(f"Images: {product.images.count()}")
```

## API Endpoints

### List Products

```http
GET /api/products/?page=1&per_page=12&category=women
```

**Response:**
```json
{
  "count": 35,
  "next": "http://localhost:8000/api/products/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "slug": "essence-mascara-lash-princess-1",
      "title": "Essence Mascara Lash Princess",
      "category": "accessories",
      "sub_category": "Beauty",
      "brand": "Essence",
      "price": 819.18,
      "price_paise": 81918,
      "currency": "INR",
      "rating": "4.94",
      "rating_count": 94,
      "images": ["https://...", "https://..."],
      "sizes": ["One Size"],
      "colors": ["Black", "Navy", "Pink"],
      "stock_by_variant": {
        "One Size_Black": 8,
        "One Size_Navy": 7,
        "One Size_Pink": 9
      },
      "stock_status": "in_stock",
      "is_featured": true,
      "tags": ["bestseller", "essence"],
      "created_at": "2024-12-04T10:30:00Z"
    }
  ]
}
```

### Get Product Detail

```http
GET /api/products/{id}/
```

### Search Products

```http
GET /api/products/?q=dress
```

### Filter Products

```http
GET /api/products/?category=women&min_price=1000&max_price=5000&size=M&color=Black
```

### Search Suggestions

```http
GET /api/products/search-suggestions/?q=shirt
```

**Response:**
```json
{
  "suggestions": [
    "Classic Cotton Shirt",
    "Linen Shirt",
    "Formal Shirt"
  ]
}
```

### Related Products

```http
GET /api/products/{id}/related/
```

## Error Handling & Fallback

### If DummyJSON is Unavailable

1. **During Import**: Command will fail with error message
2. **During API Calls**: Serves from local database (already cached)
3. **If DB Empty**: Can fallback to `sampleProducts.json`

### Retry Logic

The import command includes:
- 3 retry attempts on network errors
- 300ms delay between requests (polite fetching)
- Exponential backoff on failures

## Data Model

### Product Fields

```python
{
    "id": 123,
    "slug": "classic-cotton-tee-123",
    "title": "Classic Cotton Tee",
    "description": "...",
    "category": "women",  # or "accessories"
    "sub_category": "T-Shirts",
    "brand": "ZeeBasics",
    "base_price_paise": 129900,  # 1299.00 INR
    "currency": "INR",
    "rating": 4.5,
    "rating_count": 123,
    "tags": ["bestseller", "new"],
    "is_featured": true,
    "is_active": true,
    "dummyjson_id": 1,  # Original DummyJSON ID
    "created_at": "2024-12-04T10:30:00Z",
    "updated_at": "2024-12-04T10:30:00Z"
}
```

### ProductVariant Fields

```python
{
    "id": 456,
    "product": 123,
    "size": "M",
    "color": "Black",
    "color_hex": "#000000",
    "sku": "ZF-1-M-BLACK",
    "price_paise": 129900,
    "stock": 12,
    "is_active": true
}
```

### ProductImage Fields

```python
{
    "id": 789,
    "product": 123,
    "image_url": "https://...",
    "alt_text": "Classic Cotton Tee - Image 1",
    "is_primary": true,
    "order": 0
}
```

## Best Practices

### Initial Setup

1. Import a small batch first to test:
   ```bash
   python manage.py import_dummyjson --limit=10
   ```

2. Verify data in admin or shell

3. Import full dataset:
   ```bash
   python manage.py import_dummyjson --limit=100
   ```

### Regular Updates

Set up a cron job or scheduled task:

```bash
# Daily at 2 AM
0 2 * * * cd /path/to/backend && python manage.py import_dummyjson --limit=100 --force
```

### Development

Use `--force` flag to update existing products during development:

```bash
python manage.py import_dummyjson --limit=20 --force
```

## Troubleshooting

### Issue: No products imported

**Check:**
1. DummyJSON API is accessible: `curl https://dummyjson.com/products`
2. Category mapping is working (check console output)
3. Database connection is working

### Issue: Wrong prices

**Check:**
1. USD_TO_INR setting in `.env`
2. Price calculation in management command

### Issue: Missing images

**Check:**
1. DummyJSON image URLs are accessible
2. Fallback images are configured
3. ProductImage records are created

### Issue: No variants

**Check:**
1. Variant generation logic in `generate_variants()`
2. Stock distribution calculation
3. ProductVariant records are created

## Testing

### Unit Tests

```python
# Test price conversion
def test_price_conversion():
    usd_price = 100
    usd_to_inr = 82.0
    expected_inr = 8200.0
    expected_paise = 820000
    
    price_inr = round(usd_price * usd_to_inr, 2)
    price_paise = int(price_inr * 100)
    
    assert price_inr == expected_inr
    assert price_paise == expected_paise

# Test category mapping
def test_category_mapping():
    assert map_category('womens-dresses') == ('women', 'Womens Dresses')
    assert map_category('womens-jewellery') == ('accessories', 'Womens Jewellery')
    assert map_category('smartphones') == (None, None)
```

### Integration Tests

```bash
# Import test data
python manage.py import_dummyjson --limit=5

# Check API response
curl http://localhost:8000/api/products/

# Check product detail
curl http://localhost:8000/api/products/1/
```

## Performance

### Import Speed

- ~100 products in 30-60 seconds (with 300ms delay)
- Includes: API fetch, mapping, DB writes, variant generation

### API Response Time

- List endpoint: ~50-100ms (with pagination)
- Detail endpoint: ~30-50ms
- Search: ~100-200ms (depends on query)

## Future Enhancements

1. **Incremental Sync**: Only update changed products
2. **Image Caching**: Download and serve images locally
3. **Advanced Search**: Elasticsearch integration
4. **Real-time Sync**: Webhook-based updates
5. **Multi-source**: Combine DummyJSON with other APIs

## Support

For issues or questions:
1. Check this documentation
2. Review console output during import
3. Check Django logs
4. Verify database records

## References

- DummyJSON API: https://dummyjson.com/docs
- Django Management Commands: https://docs.djangoproject.com/en/stable/howto/custom-management-commands/
- REST Framework: https://www.django-rest-framework.org/
