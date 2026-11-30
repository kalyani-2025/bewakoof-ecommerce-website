# Bewakoof – Fashion E-Commerce Website

A Django-based fashion e-commerce website inspired by Bewakoof.com. This project demonstrates a multi-page shopping website with product listings, product details, user registration and login.

## 1. Student Details

- **Student Name:** K. V. Kalyani
- **Roll Number:** 2402110017
- **Programme:** BBA – Entrepreneurship
- **Minor:** Computer Science & Data Science

## 2. Project Objective

The objective of this project is to develop a multi-page fashion e-commerce website using the Django web framework.

The project demonstrates Django views, URL routing, HTML templates, CSS styling, static files, form handling and user authentication.

Users can explore fashion products, view product details, create an account and log in.

## 3. Website Theme and Reference

- **Website Theme:** Fashion and Lifestyle E-Commerce
- **Reference Website:** https://www.bewakoof.com/

This project is independently developed for academic purposes and is not an official Bewakoof website.

## 4. Features

- **Homepage:** Fashion-themed homepage with promotional sections and featured products.
- **Product Listings:** Browse products across different categories.
- **Product Details:** View individual product information, prices and images.
- **Product Filtering:** Search and filter products, if supported by the implementation.
- **User Registration:** Create a new account.
- **User Login:** Log in using registered account credentials.
- **Responsive Layout:** Shared navigation and page layouts using Django templates.
- **Static Assets:** Local product images, CSS and other website assets.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Website styling |
| SQLite | Database |
| Git & GitHub | Version control |

## 6. Project Structure

```text
bewakoof-ecommerce-website/
│
├── manage.py
├── requirements.txt
├── README.md
├── bewakoof_clone/
├── bewakoof_project/
├── website/
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   └── static/
│
└── screenshots/
    ├── home.png
    ├── products.png
    ├── product-details.png
    ├── login.png
    └── signup.png
```

## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/kalyani-2025/bewakoof-ecommerce-website.git
```

### Step 2: Navigate to the project folder

```bash
cd bewakoof-ecommerce-website
```

### Step 3: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 4: Activate the virtual environment

For macOS/Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply database migrations

```bash
python manage.py migrate
```

### Step 7: Start the development server

```bash
python manage.py runserver
```

### Step 8: Open the website

Visit:

http://127.0.0.1:8000/

If port 8000 is already in use, run:

```bash
python manage.py runserver 8001
```

Then visit http://127.0.0.1:8001/

## 8. Project Pages and URLs

| Page | URL |
|---|---|
| Home | `/` |
| Products | `/products/` |
| Product Details | `/products/1/` |
| Login | `/login/` |
| Sign Up | `/signup/` |

## 9. Database and Migrations

The project uses SQLite as its database.

Django migrations can be applied using:

```bash
python manage.py migrate
```

This creates the required database tables for Django's installed applications, including authentication and sessions.

Product data and custom database functionality depend on the current project implementation.

## 10. Screenshots

Screenshots of the running website are included below.

### Home Page

![Home Page](screenshots/home.png)

### Products Page

![Products Page](screenshots/products.png)

### Product Details Page

![Product Details](screenshots/product-details.png)

### Login Page

![Login Page](screenshots/login.png)

### Sign Up Page

![Sign Up Page](screenshots/signup.png)

## 11. Screen Recording

A demonstration recording is included separately with the project submission.

The recording demonstrates:

1. Starting the Django development server.
2. Opening the Home Page.
3. Navigating to the Products Page.
4. Opening a Product Details Page.
5. Opening the Login Page.
6. Opening the Sign Up Page.

## 12. Limitations and Future Improvements

Possible future improvements include:

- Shopping cart functionality.
- Payment gateway integration.
- Database-driven product management.
- Order tracking and management.
- Wishlist functionality.
- User profile management.

## 13. GitHub Repository

https://github.com/kalyani-2025/bewakoof-ecommerce-website

## 14. Disclaimer

This project is developed for academic and educational purposes. It is inspired by Bewakoof.com and is not affiliated with, sponsored by or officially associated with Bewakoof. the design and shopping experience of Bewakoof.com. It is not an official Bewakoof product and is not affiliated with the brand.



## Project Demonstration Video

[Watch the Bewakoof Website Demo](https://drive.google.com/file/d/1_4qZpb_d-RneoRys5E1Sgu7VIQ_DPQcq/view?usp=sharing)

The video demonstrates the website navigation, including the Home, Products, Product Details, Login and Sign Up pages.
