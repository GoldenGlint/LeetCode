from django.db import models


class Borrower(models.Model):
    name = models.CharField(max_length=100)


class Book(models.Model):
    title = models.CharField(max_length=100)


class Loan(models.Model):
    borrower = models.ForeignKey(Borrower, related_name="loans", on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.PROTECT)
    returned = models.BooleanField(default=False)
