from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Listing


@require_GET
def listings(request):
    category = request.GET.get("category")

    results = Listing.objects.filter(active=True)

    if category:
        results=results.filter(category=category)

    rows = list(results.order_by("id").values("id", "name", "category"))
    return JsonResponse({"listings": rows})
