# 🛍️ ZeeFash - Modern E-Commerce Platform

A full-stack fashion e-commerce application built with Django REST Framework and React.

![ZeeFash](https://img.shields.io/badge/Status-Complete-success)
![Django](https://img.shields.io/badge/Django-5.2.6-green)
![React](https://img.shields.io/badge/React-18-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-12+-blue)

## ✨ Features

### 🎨 Modern UI/UX
- Beautiful gradient designs with smooth animations
- Fully responsive layout (mobile, tablet, desktop)
- Intuitive navigation and user experience
- Loading states and error handling
- Modern card-based layouts

### 🛒 E-Commerce Functionality
- **Product Catalog**: Browse products with filtering and sorting
- **Product Details**: Detailed product pages with images and variants
- **Shopping Cart**: Add, update, remove items with real-time totals
- **Wishlist**: Save favorite products for later
- **User Authentication**: Secure JWT-based login/register
- **Category Filtering**: Filter by Men, Women, Kids
- **Search**: Find products quickly
- **Stock Management**: Real-time stock tracking

### 🔧 Technical Features
- RESTful API with Django REST Framework
- JWT Authentication with token refresh
- Context API for global state management
- LocalStorage persistence for cart/wishlist
- Axios interceptors for API calls
- PostgreSQL database
- API documentation with Swagger/OpenAPI

## 🚀 Quick Start

### Prerequisites
```bash
- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
```

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd zeefash
```

2. **Backend Setup**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
cd backend
python manage.py migrate
python manage.py seed_products
python manage.py createsuperuser
python manage.py runserver
```

3. **Frontend Setup** (in a new terminal)
```bash
cd frontend
npm install
npm run dev
```

4. **Access the Application**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/api/docs/
- Admin Panel: http://localhost:8000/admin/

### Quick Start Script

**Windows (PowerShell):**
```powershell
.\start-dev.ps1
```

**Linux/Mac:**
```bash
chmod +x start-dev.sh
./start-dev.sh
```

## 📁 Project Structure

```
zeefash/
├── backend/
│   ├── backend/
│   │   ├── accounts/          # User authentication
│   │   ├── products/          # Product management
│   │   ├── cart/              # Shopping cart
│   │   ├── wishlist/          # Wishlist functionality
│   │   ├── orders/            # Order management
│   │   └── backend/           # Django settings
│   ├── seed_data/             # Sample data
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/        # Reusable components
│   │   ├── pages/             # Page components
│   │   ├── context/           # Context providers
│   │   ├── services/          # API services
│   │   └── config.js          # Configuration
│   └── package.json
│
└── README.md
```

## 🎯 API Endpoints

### Authentication
```
POST   /api/accounts/register/        Register new user
POST   /api/accounts/login/           Login user
POST   /api/accounts/logout/          Logout user
POST   /api/accounts/token/refresh/   Refresh JWT token
```

### Products
```
GET    /api/products/                 List all products
GET    /api/products/featured/        Featured products
GET    /api/products/{id}/            Product details
GET    /api/products/{id}/related/    Related products
GET    /api/products/search-suggestions/  Search suggestions
GET    /api/products/stock-check/     Check variant stock
```

### Cart (Authenticated)
```
GET    /api/cart/                     Get user's cart
POST   /api/cart/add/                 Add item to cart
PATCH  /api/cart/{id}/                Update cart item
DELETE /api/cart/{id}/                Remove cart item
DELETE /api/cart/clear/               Clear cart
```

### Wishlist (Authenticated)
```
GET    /api/wishlist/                 Get user's wishlist
POST   /api/wishlist/add/             Add to wishlist
DELETE /api/wishlist/{id}/            Remove from wishlist
```

### Orders (Authenticated)
```
GET    /api/orders/                   List user's orders
POST   /api/orders/                   Create new order
GET    /api/orders/{id}/              Order details
```

## 🎨 Design Features

### Color Scheme
- Primary: Indigo (#6366f1)
- Secondary: Pink (#ec4899)
- Accent: Amber (#f59e0b)
- Dark: Slate (#0f172a)

### UI Components
- Gradient backgrounds and buttons
- Smooth hover animations
- Card-based layouts
- Responsive grid systems
- Modern typography
- Icon-based navigation

## 🛠️ Tech Stack

### Backend
- **Framework**: Django 5.2.6
- **API**: Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT (djangorestframework-simplejwt)
- **CORS**: django-cors-headers
- **API Docs**: drf-spectacular

### Frontend
- **Framework**: React 18
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **State Management**: Context API
- **Styling**: CSS3 with CSS Variables
- **Build Tool**: Vite

## 📝 Environment Variables

### Backend (.env)
```env
DJANGO_SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=zeefash_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

### Frontend (config.js)
```javascript
export const API_BASE_URL = 'http://localhost:8000/api';
```

## 🧪 Testing

See [TEST_CHECKLIST.md](TEST_CHECKLIST.md) for comprehensive testing guide.

## 📚 Documentation

- [Setup Instructions](SETUP_INSTRUCTIONS.md)
- [API Documentation](http://localhost:8000/api/docs/) (when running)
- [Test Checklist](TEST_CHECKLIST.md)

## 🔐 Security Features

- JWT token authentication
- Password hashing with Django's built-in system
- CORS protection
- CSRF protection
- SQL injection protection (Django ORM)
- XSS protection

## 🚧 Future Enhancements

- [ ] Payment gateway integration (Stripe/Razorpay)
- [ ] Order tracking
- [ ] Email notifications
- [ ] Product reviews and ratings
- [ ] Advanced search with filters
- [ ] User profile management
- [ ] Address management
- [ ] Coupon/discount system
- [ ] Admin dashboard
- [ ] Analytics and reporting

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Built with ❤️ for modern e-commerce

## 🙏 Acknowledgments

- Product images from Unsplash
- Icons: Emoji-based for simplicity
- Inspiration: Modern e-commerce platforms

---

**Happy Shopping! 🛍️**
