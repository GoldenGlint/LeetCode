from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Product
from .services import calculate_quote


@require_GET
def quote(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return JsonResponse({"error": "Product not found"}, status=404)

    try:
        quantity = int(request.GET.get("quantity", "1"))
    except ValueError:
        return JsonResponse({"error": "Invalid quantity"}, status=400)

    method = request.GET.get("method", "standard")
    if quantity <= 0 or method not in ("standard", "express"):
        return JsonResponse({"error": "Invalid quote parameters"}, status=400)

    result = calculate_quote(product.price_cents, quantity, method)
    return JsonResponse(result)
