from django.test import TestCase
from .models import Product


class QuoteTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name="Desk lamp", price_cents=2500)
        self.url = f"/quotes/products/{self.product.id}/"

    def test_standard_below_minimum(self):
        response = self.client.get(self.url, {"quantity": 1, "method": "standard"})
        actual = response.json()
        expected = {"subtotal_cents": 2500, "shipping_cents": 500, "total_cents": 3000}
        self.assertEqual(actual, expected)

    def test_standard_at_minimum_is_free(self):
        response = self.client.get(self.url, {"quantity": 2, "method": "standard"})
        expected = {"subtotal_cents": 5000, "shipping_cents": 0, "total_cents": 5000}
        self.assertEqual(response.json(), expected)

    def test_standard_above_minimum_is_free(self):
        response = self.client.get(self.url, {"quantity": 3, "method": "standard"})
        self.assertEqual(response.json()["shipping_cents"], 0)

    def test_express_below_minimum(self):
        response = self.client.get(self.url, {"quantity": 1, "method": "express"})
        self.assertEqual(response.json()["total_cents"], 3700)

    def test_express_at_minimum(self):
        response = self.client.get(self.url, {"quantity": 2, "method": "express"})
        actual = response.json()
        expected = {"subtotal_cents": 5000, "shipping_cents": 1200, "total_cents": 6200}
        self.assertEqual(actual, expected)

    def test_express_above_minimum(self):
        response = self.client.get(self.url, {"quantity": 3, "method": "express"})
        self.assertEqual(response.json()["total_cents"], 8700)

    def test_invalid_request(self):
        response = self.client.get(self.url, {"quantity": 0, "method": "standard"})
        self.assertEqual(response.status_code, 400)

    def test_unknown_product(self):
        response = self.client.get("/quotes/products/99999/")
        self.assertEqual(response.status_code, 404)
