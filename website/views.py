from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import Http404
from django.shortcuts import redirect, render

# Sample data (no database needed for the pages)
PRODUCTS = [
    {"id": 1, "name": "Men's Black Oversized T-shirt", "gender": "Men", "type": "T-Shirts", "fit": "Oversized Fit",
     "rating": "4.7", "price": 699, "mrp": 1349, "offer": "Buy 2 for 1199", "emoji": "👕",
     "description": "A soft cotton oversized tee with a relaxed drop shoulder."},
    {"id": 2, "name": "Men's White Graphic Printed T-shirt", "gender": "Men", "type": "T-Shirts", "fit": "Regular Fit",
     "rating": "4.8", "price": 449, "mrp": 999, "offer": "Buy 3 for 1199", "emoji": "👕",
     "description": "A regular fit tee with a bold graphic print on the front."},
    {"id": 3, "name": "Men's Navy Blue Polo T-shirt", "gender": "Men", "type": "T-Shirts", "fit": "Regular Fit",
     "rating": "4.5", "price": 999, "mrp": 2499, "offer": "", "emoji": "👕",
     "description": "A textured polo that works for college and weekends alike."},
    {"id": 4, "name": "Men's Grey Pullover Hoodie", "gender": "Men", "type": "Hoodies", "fit": "Oversized Fit",
     "rating": "4.6", "price": 1199, "mrp": 2499, "offer": "", "emoji": "🧥",
     "description": "A warm fleece hoodie with a kangaroo pocket and a drawstring hood."},
    {"id": 5, "name": "Men's Black Cotton Joggers", "gender": "Men", "type": "Joggers", "fit": "Slim Fit",
     "rating": "4.4", "price": 799, "mrp": 1799, "offer": "Buy 2 for 1399", "emoji": "👖",
     "description": "Comfortable joggers with an elastic waist and ankle cuffs."},
    {"id": 6, "name": "Men's Blue Baggy Cargo Jeans", "gender": "Men", "type": "Jeans", "fit": "Baggy Fit",
     "rating": "4.5", "price": 1349, "mrp": 2999, "offer": "", "emoji": "👖",
     "description": "Loose fit cargo jeans with plenty of pockets for everyday wear."},
    {"id": 7, "name": "Women's Pink Boyfriend T-shirt", "gender": "Women", "type": "T-Shirts", "fit": "Boyfriend Fit",
     "rating": "4.8", "price": 549, "mrp": 1199, "offer": "Buy 2 for 999", "emoji": "👚",
     "description": "A relaxed boyfriend fit tee in a soft pastel shade."},
    {"id": 8, "name": "Women's Beige Zip-Up Hoodie", "gender": "Women", "type": "Hoodies", "fit": "Regular Fit",
     "rating": "4.6", "price": 1099, "mrp": 2299, "offer": "", "emoji": "🧥",
     "description": "A cosy zip-up hoodie for cool evenings and weekend trips."},
    {"id": 9, "name": "Women's Black Straight Fit Jeans", "gender": "Women", "type": "Jeans", "fit": "Straight Fit",
     "rating": "4.4", "price": 1299, "mrp": 2799, "offer": "", "emoji": "👖",
     "description": "High rise straight fit jeans that go with everything."},
    {"id": 10, "name": "Printed Mobile Cover", "gender": "Accessories", "type": "Mobile Covers", "fit": "",
     "rating": "4.6", "price": 199, "mrp": 499, "offer": "Buy 2 for 349", "emoji": "📱",
     "description": "A slim, scratch-resistant phone cover with a quirky design."},
    {"id": 11, "name": "Casual Laptop Backpack", "gender": "Accessories", "type": "Backpacks", "fit": "",
     "rating": "4.5", "price": 699, "mrp": 1499, "offer": "", "emoji": "🎒",
     "description": "A roomy backpack with a laptop sleeve, made for college and travel."},
    {"id": 12, "name": "Unisex Printed Sliders", "gender": "Accessories", "type": "Sliders", "fit": "",
     "rating": "4.3", "price": 399, "mrp": 899, "offer": "", "emoji": "🩴",
     "description": "Light, soft sliders for the beach, the gym or just around the house."},
]

# work out the discount and the display prices once
for p in PRODUCTS:
    p["off"] = round((p["mrp"] - p["price"]) * 100 / p["mrp"])
    p["price_text"] = "₹{:,}".format(p["price"])
    p["mrp_text"] = "₹{:,}".format(p["mrp"])
    p["image"] = "website/img/products/{}.jpg".format(p["id"])


def home(request):
    return render(request, "website/home.html", {"featured": PRODUCTS[:3]})


def products(request):
    gender = request.GET.get("gender", "").strip()
    query = request.GET.get("q", "").strip()
    sort = request.GET.get("sort", "popularity")

    items = PRODUCTS
    if gender:
        items = [p for p in items if p["gender"] == gender]
    if query:
        items = [p for p in items if query.lower() in p["name"].lower() or query.lower() in p["type"].lower()]
    if sort == "low":
        items = sorted(items, key=lambda p: p["price"])
    elif sort == "high":
        items = sorted(items, key=lambda p: p["price"], reverse=True)
    elif sort == "new":
        items = sorted(items, key=lambda p: p["id"], reverse=True)

    title = query or gender or "All Products"
    return render(request, "website/products.html", {
        "products": items, "gender": gender, "query": query, "sort": sort, "title": title,
    })


def product_detail(request, product_id):
    for product in PRODUCTS:
        if product["id"] == product_id:
            return render(request, "website/product_detail.html", {"product": product})
    raise Http404("Product not found")


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        if not email or not password:
            messages.error(request, "Please enter your email and password.")
        else:
            user = authenticate(request, username=email, password=password)
            if user is None:
                messages.error(request, "Email or password is incorrect.")
            else:
                login(request, user)
                messages.success(request, "Welcome back, " + user.first_name + "!")
                return redirect("home")
    return render(request, "website/login.html")


def signup_view(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        confirm = request.POST.get("confirm_password", "")

        try:
            validate_email(email)
            email_ok = True
        except ValidationError:
            email_ok = False

        if not name or not email or not password or not confirm:
            messages.error(request, "Please fill in every field.")
        elif not email_ok:
            messages.error(request, "Please enter a valid email address.")
        elif len(password) < 8:
            messages.error(request, "Your password must be at least 8 characters long.")
        elif password != confirm:
            messages.error(request, "The passwords do not match.")
        elif User.objects.filter(username=email).exists():
            messages.error(request, "An account with this email already exists.")
        else:
            # create_user stores the password as a hash, never as plain text
            User.objects.create_user(username=email, email=email, password=password, first_name=name)
            messages.success(request, "Your account has been created. Please log in.")
            return redirect("login")
    return render(request, "website/signup.html")
