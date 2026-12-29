from django.test import TestCase
from .models import Listing


class CatalogTests(TestCase):
    def setUp(self):
        self.mouse = Listing.objects.create(name="Mouse", category="electronics")
        self.book = Listing.objects.create(name="Python book", category="books")
        self.old = Listing.objects.create(name="Old cable", category="electronics", active=False)

    def test_no_category_returns_all_active_listings(self):
        response = self.client.get("/catalog/listings/")
        actual = [listing["id"] for listing in response.json()["listings"]]
        expected = [self.mouse.id, self.book.id]
        self.assertEqual(response.status_code, 200)
        self.assertEqual(actual, expected)

    def test_electronics_only(self):
        response = self.client.get("/catalog/listings/", {"category": "electronics"})
        actual = [listing["id"] for listing in response.json()["listings"]]
        expected = [self.mouse.id]
        self.assertEqual(actual, expected)

    def test_books_only(self):
        response = self.client.get("/catalog/listings/", {"category": "books"})
        actual = [listing["id"] for listing in response.json()["listings"]]
        expected = [self.book.id]
        self.assertEqual(actual, expected)

    def test_unknown_category_returns_empty_list(self):
        response = self.client.get("/catalog/listings/", {"category": "furniture"})
        self.assertEqual(response.json()["listings"], [])

    def test_inactive_listing_stays_hidden(self):
        response = self.client.get("/catalog/listings/", {"category": "electronics"})
        actual = [listing["id"] for listing in response.json()["listings"]]
        self.assertNotIn(self.old.id, actual)

    def test_empty_category_is_treated_as_no_filter(self):
        response = self.client.get("/catalog/listings/", {"category": ""})
        actual = [listing["name"] for listing in response.json()["listings"]]
        self.assertEqual(actual, ["Mouse", "Python book"])
