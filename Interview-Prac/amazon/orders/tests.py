from django.test import TestCase
from django.urls import reverse
from .models import Item, Order, OrderLine


class OrderTests(TestCase):
    def setUp(self):
        self.item = Item.objects.create(name="Mouse", stock=10)
        self.other = Item.objects.create(name="Monitor", stock=4)
        self.order = Order.objects.create()
        self.url = reverse("cancel-order", args=[self.order.id])

    def add_line(self, item, quantity):
        OrderLine.objects.create(order=self.order, item=item, quantity=quantity)

    def test_detail_contains_lines(self):
        self.add_line(self.item, 2)
        data = self.client.get(reverse("order-detail", args=[self.order.id])).json()
        self.assertEqual(data["lines"], [{"item_id": self.item.id, "quantity": 2}])

    def test_cancel_single_unit(self):
        self.add_line(self.item, 1)
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], Order.Status.CANCELLED)
        self.item.refresh_from_db()
        self.assertEqual(self.item.stock, 11)

    def test_cancel_multiple_units(self):
        self.add_line(self.item, 4)
        self.client.post(self.url)
        self.item.refresh_from_db()
        self.assertEqual(self.item.stock, 14)

    def test_cancel_multiple_lines(self):
        self.add_line(self.item, 3)
        self.add_line(self.other, 2)
        self.client.post(self.url)
        self.item.refresh_from_db()
        self.other.refresh_from_db()
        self.assertEqual((self.item.stock, self.other.stock), (13, 6))

    def test_duplicate_item_lines_accumulate(self):
        self.add_line(self.item, 2)
        self.add_line(self.item, 3)
        self.client.post(self.url)
        self.item.refresh_from_db()
        self.assertEqual(self.item.stock, 15)

    def test_repeated_cancel_does_not_restore_twice(self):
        self.add_line(self.item, 1)
        self.client.post(self.url)
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, 200)
        self.item.refresh_from_db()
        self.assertEqual(self.item.stock, 11)

    def test_shipped_order_cannot_be_cancelled(self):
        self.add_line(self.item, 2)
        self.order.status = Order.Status.SHIPPED
        self.order.save()
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, 409)
        self.item.refresh_from_db()
        self.order.refresh_from_db()
        self.assertEqual(self.item.stock, 10)
        self.assertEqual(self.order.status, Order.Status.SHIPPED)

    def test_missing_order(self):
        self.assertEqual(self.client.post(reverse("cancel-order", args=[99999])).status_code, 404)
