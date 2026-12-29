from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from .models import Product


@require_GET
def products(request):
    records = Product.objects.order_by("id").values("id", "name", "stock")
    return JsonResponse({"products": list(records)})


@require_GET
def product_detail(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return JsonResponse({"error": "Product not found"}, status=404)

    return JsonResponse({
        "id": product.id,
        "name": product.name,
        "stock": product.stock,
    })


@require_POST
def restock(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return JsonResponse({"error": "Product not found"}, status=404)

    try:
        quantity = int(request.POST.get("quantity", ""))
    except ValueError:
        return JsonResponse({"error": "Quantity must be an integer"}, status=400)

    if quantity <= 0:
        return JsonResponse({"error": "Quantity must be positive"}, status=400)

    product.stock += quantity
    Product.objects.filter(id=product_id).update(stock=product.stock)
    return JsonResponse({"id": product.id, "stock": product.stock})
