# ShoeKart - E-Commerce Platform

A complete Django-based e-commerce platform for shoes with user authentication, shopping cart, and admin panel.

## Features
- Product catalog with categories and filtering
- User registration and authentication
- Shopping cart and checkout
- Order management
- Admin panel for product and order management
- Responsive design

## Installation
1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Create superuser: `python manage.py createsuperuser`
7. Run server: `python manage.py runserver`

## Usage
- Visit http://127.0.0.1:8000/ for the main site
- Visit http://127.0.0.1:8000/admin/ for admin panel
