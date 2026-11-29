from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("products/", views.products, name="products"),
    path("products/<int:product_id>/", views.product_detail, name="product_detail"),
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
]
