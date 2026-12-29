from django.urls import path
from . import views

urlpatterns = [
    path("borrowers/<int:borrower_id>/loans/", views.active_loans, name="lending-loans"),
]
