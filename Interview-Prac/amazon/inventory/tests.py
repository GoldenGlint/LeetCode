from django.test import TestCase
from django.urls import reverse
from .models import Product


class InventoryTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name="Keyboard", stock=5)

    def test_list_products(self):
        response = self.client.get(reverse("products"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["products"][0]["name"], "Keyboard")

    def test_detail(self):
        response = self.client.get(reverse("product-detail", args=[self.product.id]))
        self.assertEqual(response.json()["stock"], 5)

    def test_restock_returns_new_quantity(self):
        response = self.client.post(reverse("restock", args=[self.product.id]), {"quantity": 3})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["stock"], 8)

    def test_restock_is_visible_in_later_request(self):
        self.client.post(reverse("restock", args=[self.product.id]), {"quantity": 3})
        response = self.client.get(reverse("product-detail", args=[self.product.id]))
        self.assertEqual(response.json()["stock"], 8)

    def test_two_restock_requests_accumulate(self):
        url = reverse("restock", args=[self.product.id])
        self.client.post(url, {"quantity": 3})
        response = self.client.post(url, {"quantity": 2})
        self.assertEqual(response.json()["stock"], 10)

    def test_invalid_quantity_does_not_change_stock(self):
        for value in ["-2", "0", "abc", ""]:
            with self.subTest(value=value):
                response = self.client.post(
                    reverse("restock", args=[self.product.id]), {"quantity": value}
                )
                self.assertEqual(response.status_code, 400)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 5)

    def test_missing_product(self):
        response = self.client.post(reverse("restock", args=[99999]), {"quantity": 3})
        self.assertEqual(response.status_code, 404)
