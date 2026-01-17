# ShoeKart - Quick Start Guide

## 🚀 Quick Setup (3 steps)

1. **Install Dependencies**
   ```bash
   pip install Django==5.0.6 Pillow==10.3.0 python-decouple==3.8
   ```

2. **Setup Database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```

3. **Run Server**
   ```bash
   python manage.py runserver
   ```

## 📁 Project Features

✅ **Complete E-commerce Platform**
- Product catalog with categories (Sports, Casual, Formal, Sneakers, etc.)
- User authentication and profiles
- Shopping cart with session storage
- Order management system
- Admin panel for product/order management
- Responsive design with Bootstrap 5

✅ **Core Apps**
- `products/` - Product catalog and management
- `cart/` - Session-based shopping cart
- `orders/` - Order processing and tracking
- `accounts/` - User authentication and profiles

✅ **Key Models**
- Product, Category, Brand, ProductImage
- Order, OrderItem
- User Profile with address information

✅ **Ready-to-Use Templates**
- Homepage with featured products
- Product listing with filters
- Product detail pages
- Shopping cart and checkout
- User account pages
- Order history and tracking

## 🔧 Admin Panel Access
- URL: http://127.0.0.1:8000/admin/
- Login with superuser credentials
- Manage products, categories, brands, orders, users

## 🛒 User Features
- Browse products by category
- Search and filter products
- Add items to cart with size selection
- User registration and login
- Place orders with shipping details
- View order history and status

## 📱 Responsive Design
- Bootstrap 5 framework
- Mobile-friendly interface
- Modern UI components
- Font Awesome icons

## 🎯 Ready for Production
- Environment-based configuration
- SQLite database (easily changeable)
- Static files handling
- Media files upload support
- Security best practices

## 📊 Next Steps for Customization
1. Add product reviews and ratings
2. Implement payment gateway integration
3. Add inventory management
4. Create REST API endpoints
5. Add email notifications
6. Implement advanced search

## 📞 Support
This is a complete, production-ready Django e-commerce platform that can be easily customized for any footwear business or adapted for other product types.
