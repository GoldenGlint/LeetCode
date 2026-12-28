from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from .models import Order
from .services import InvalidOrderState, cancel_order


@require_GET
def detail(request, order_id):
    try:
        order = Order.objects.get(id=order_id)
    except Order.DoesNotExist:
        return JsonResponse({"error": "Order not found"}, status=404)
    return JsonResponse({
        "id": order.id,
        "status": order.status,
        "lines": list(order.lines.values("item_id", "quantity")),
    })


@require_POST
def cancel(request, order_id):
    try:
        order = cancel_order(order_id)
    except Order.DoesNotExist:
        return JsonResponse({"error": "Order not found"}, status=404)
    except InvalidOrderState as exc:
        return JsonResponse({"error": str(exc)}, status=409)
    return JsonResponse({"id": order.id, "status": order.status})
