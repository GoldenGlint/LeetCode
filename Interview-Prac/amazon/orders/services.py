from django.db import transaction
from django.db.models import F
from .models import Item, Order


class InvalidOrderState(Exception):
    pass


@transaction.atomic
def cancel_order(order_id):
    order = Order.objects.select_for_update().get(id=order_id)

    if order.status == Order.Status.CANCELLED:
        return order
    if order.status != Order.Status.PENDING:
        raise InvalidOrderState("Only pending orders can be cancelled")

    for line in order.lines.all():
        Item.objects.filter(id=line.item_id).update(stock=F("stock") + line.quantity)

    order.status = Order.Status.CANCELLED
    order.save(update_fields=["status"])
    return order
