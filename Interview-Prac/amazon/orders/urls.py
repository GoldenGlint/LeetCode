from django.urls import path
from . import views

urlpatterns = [
    path("<int:order_id>/", views.detail, name="order-detail"),
    path("<int:order_id>/cancel/", views.cancel, name="cancel-order"),
]
