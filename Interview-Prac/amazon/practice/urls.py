from django.urls import include, path

urlpatterns = [
    path("inventory/", include("inventory.urls")),
    path("orders/", include("orders.urls")),
    path("bookings/", include("bookings.urls")),
    path("catalog/", include("catalog.urls")),
    path("lending/", include("lending.urls")),
    path("quotes/", include("quotes.urls")),
]
