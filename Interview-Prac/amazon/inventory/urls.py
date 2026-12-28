from django.urls import path
from . import views

urlpatterns = [
    path("products/", views.products, name="products"),
    path("products/<int:product_id>/", views.product_detail, name="product-detail"),
    path("products/<int:product_id>/restock/", views.restock, name="restock"),
]
