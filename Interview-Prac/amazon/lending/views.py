from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Borrower, Loan


@require_GET
def active_loans(request, borrower_id):
    if not Borrower.objects.filter(id=borrower_id).exists():
        return JsonResponse({"error": "Borrower not found"}, status=404)

    loans = Loan.objects.filter(borrower_id=borrower_id, returned=False).order_by("id")

    result = list(loans.values("id", "borrower_id", "book_id"))
    return JsonResponse({"loans": result})
