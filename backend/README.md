# ZeeFash Backend API

Django REST API for ZeeFash Fashion E-Commerce platform.

## Features

- JWT Authentication
- Product management with variants (size/color)
- Shopping cart with stock validation
- Wishlist functionality
- Order processing with delivery estimates
- Product reviews and ratings
- Search and filtering
- Server-side pagination
- OpenAPI/Swagger documentation

## Tech Stack

- Python 3.10+
- Django 5.2
- Django REST Framework
- PostgreSQL
- JWT Authentication
- Docker & Docker Compose

## Setup Instructions

### Prerequisites

- Python 3.10+
- PostgreSQL (or use Docker)
- pip

### Local Setup (Without Docker)

1. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment**
Create `.env` file in backend directory (see `.env.example`)

4. **Run migrations**
```bash
cd backend
python manage.py migrate
```

5. **Create superuser (optional)**
```bash
python manage.py createsuperuser
```

6. **Seed products**
```bash
python manage.py seed_products ../seed_data/sampleProducts.json
```

7. **Run development server**
```bash
python manage.py runserver
```

API will be available at `http://localhost:8000/api/`

### Docker Setup

1. **Build and run**
```bash
docker-compose up --build
```

2. **Run migrations (in another terminal)**
```bash
docker-compose exec web python manage.py migrate
```

3. **Seed products**
```bash
docker-compose exec web python manage.py seed_products ../seed_data/sampleProducts.json
```

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/api/docs/`
- OpenAPI Schema: `http://localhost:8000/api/schema/`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login
- `POST /api/auth/token/refresh/` - Refresh JWT token
- `GET /api/auth/profile/` - Get user profile
- `PUT /api/auth/profile/` - Update profile
- `POST /api/auth/change-password/` - Change password
- `POST /api/auth/onboarding/` - Complete onboarding
- `GET /api/auth/addresses/` - List addresses
- `POST /api/auth/addresses/` - Create address

### Products
- `GET /api/products/` - List products (with filters & pagination)
- `GET /api/products/featured/` - Featured products
- `GET /api/products/{id}/` - Product details
- `GET /api/products/{id}/related/` - Related products
- `GET /api/products/{id}/reviews/` - Product reviews
- `POST /api/products/{id}/reviews/` - Add review (auth required)
- `GET /api/products/search/suggestions/` - Search suggestions
- `GET /api/products/stock/` - Check variant stock

### Cart
- `GET /api/cart/` - Get cart (auth required)
- `POST /api/cart/items/` - Add to cart (auth required)
- `PUT /api/cart/items/{id}/` - Update cart item (auth required)
- `DELETE /api/cart/items/{id}/delete/` - Remove from cart (auth required)
- `POST /api/cart/merge/` - Merge guest cart (auth required)
- `DELETE /api/cart/clear/` - Clear cart (auth required)

### Wishlist
- `GET /api/wishlist/` - List wishlist (auth required)
- `POST /api/wishlist/add/` - Add to wishlist (auth required)
- `DELETE /api/wishlist/{product_id}/` - Remove from wishlist (auth required)
- `GET /api/wishlist/{product_id}/check/` - Check if in wishlist (auth required)

### Orders
- `POST /api/orders/checkout/` - Place order (auth required)
- `GET /api/orders/` - List orders (auth required)
- `GET /api/orders/{order_id}/` - Order details (auth required)
- `GET /api/orders/delivery/estimate/` - Delivery estimate

## Query Parameters

### Product Listing
- `q` - Search query
- `category` - Filter by category (men/women/kids)
- `size` - Filter by size
- `color` - Filter by color
- `min_price` - Minimum price (INR)
- `max_price` - Maximum price (INR)
- `min_rating` - Minimum rating
- `sort` - Sort by (price_low/price_high/rating/newest/popularity)
- `page` - Page number
- `per_page` - Items per page (default: 12)

## Demo Credentials

- Email: `example@example.com` or `example.com`
- Password: `examplepassword` or `example password`

## Currency

All prices are stored in paise (1 INR = 100 paise) and returned in INR.

## Database Schema

### Models
- **User** - Custom user model with theme preferences
- **Address** - User shipping/billing addresses
- **Product** - Main product information
- **ProductImage** - Product images
- **ProductVariant** - Size/color combinations with stock
- **Review** - Product reviews
- **Cart** - User shopping cart
- **CartItem** - Items in cart
- **Wishlist** - User wishlist
- **Order** - Customer orders
- **OrderItem** - Items in order

## Admin Panel

Access Django admin at `http://localhost:8000/admin/`

Create superuser:
```bash
python manage.py createsuperuser
```

## Development

### Adding More Products

Edit `seed_data/sampleProducts.json` and run:
```bash
python manage.py seed_products seed_data/sampleProducts.json
```

### Running Tests

```bash
python manage.py test
```

## Production Considerations

- Set `DEBUG=False` in production
- Use environment variables for secrets
- Configure ALLOWED_HOSTS
- Set up proper CORS origins
- Use production-grade database
- Configure static/media file serving
- Set up SSL/HTTPS
- Implement rate limiting
- Add logging and monitoring

## License

MIT
