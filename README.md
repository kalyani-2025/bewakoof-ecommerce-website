
# Bewakoof – E-commerce Website Clone

A Django-based fashion e-commerce website inspired by Bewakoof.com. This project recreates the shopping experience with a responsive interface, product listings, product details, user authentication and product filtering.

## Project Overview

The project is developed using Python and Django, with HTML and CSS for the frontend.

It demonstrates how a multi-page e-commerce website can be structured using Django templates, views, URL routing, static files and authentication.

## Features

- **Homepage:** Fashion-themed homepage with promotional sections and featured products.
- **Product Listings:** Browse products across Men, Women and Accessories categories.
- **Product Details:** View individual product information, prices, discounts and images.
- **Product Filtering:** Filter products by category and search by product name or type.
- **Product Sorting:** Sort products by price (low to high / high to low) and newest.
- **User Registration:** Sign up using the registration form.
- **User Login:** Authenticate registered users using Django authentication.
- **Responsive Design:** Shared navigation and page layouts using Django template inheritance.
- **Product Images:** Local product images and static assets.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and layout |
| SQLite | Database |
| Git & GitHub | Version control |

## Project Structure

```text
bewakoof/
│
├── manage.py
├── requirements.txt
├── .gitignore
│
├── bewakoof_clone/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── website/
    ├── views.py
    ├── urls.py
    ├── apps.py
    │
    ├── templates/
    │   └── website/
    │       ├── base.html
    │       ├── home.html
    │       ├── products.html
    │       ├── product_detail.html
    │       ├── login.html
    │       └── signup.html
    │
    └── static/
        └── website/
            ├── css/
            │   └── style.css
            └── img/
                ├── logo.png
                ├── men.jpg
                ├── women.jpg
                └── products/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kalyani-2025/bewakoof-ecommerce-website.git
```

### 2. Navigate to the project folder

```bash
cd bewakoof-ecommerce-website
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

### 6. Open the website

Visit:

http://127.0.0.1:8000/

## Project Pages

| Page | URL |
|---|---|
| Home | `/` |
| Products | `/products/` |
| Product Details | `/products/<id>/` |
| Login | `/login/` |
| Sign Up | `/signup/` |

## Future Improvements

- Shopping cart functionality
- Payment gateway integration
- Database-driven product management
- Order tracking and management
- User profile and account management
- Wishlist functionality

## Disclaimer

This is an educational project inspired by the design and shopping experience of Bewakoof.com. It is not an official Bewakoof product and is not affiliated with the brand.

