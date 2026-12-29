from django.test import TestCase
from .models import Book, Borrower, Loan


class LendingTests(TestCase):
    def setUp(self):
        self.alice = Borrower.objects.create(name="Alice")
        self.bob = Borrower.objects.create(name="Bob")
        self.charlie = Borrower.objects.create(name="Charlie")

        self.book_a = Book.objects.create(title="Algorithms")
        self.book_b = Book.objects.create(title="Python")
        self.book_c = Book.objects.create(title="Databases")

        self.alice_first = Loan.objects.create(borrower=self.alice, book=self.book_b)
        self.alice_second = Loan.objects.create(borrower=self.alice, book=self.book_c)
        self.bob_first = Loan.objects.create(borrower=self.bob, book=self.book_a)
        self.returned = Loan.objects.create(borrower=self.alice, book=self.book_a, returned=True)

    def test_alice_sees_her_two_active_loans(self):
        response = self.client.get(f"/lending/borrowers/{self.alice.id}/loans/")
        actual = [loan["id"] for loan in response.json()["loans"]]
        expected = [self.alice_first.id, self.alice_second.id]
        self.assertEqual(response.status_code, 200)
        self.assertEqual(actual, expected)

    def test_bob_sees_only_his_loan(self):
        response = self.client.get(f"/lending/borrowers/{self.bob.id}/loans/")
        actual = [loan["id"] for loan in response.json()["loans"]]
        expected = [self.bob_first.id]
        self.assertEqual(actual, expected)

    def test_borrower_without_loans_gets_empty_list(self):
        response = self.client.get(f"/lending/borrowers/{self.charlie.id}/loans/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["loans"], [])

    def test_returned_book_is_not_listed(self):
        response = self.client.get(f"/lending/borrowers/{self.alice.id}/loans/")
        actual = [loan["id"] for loan in response.json()["loans"]]
        self.assertNotIn(self.returned.id, actual)

    def test_missing_borrower(self):
        response = self.client.get("/lending/borrowers/99999/loans/")
        self.assertEqual(response.status_code, 404)

    def test_response_has_loans_list(self):
        response = self.client.get(f"/lending/borrowers/{self.alice.id}/loans/")
        self.assertIsInstance(response.json()["loans"], list)
