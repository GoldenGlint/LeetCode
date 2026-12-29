from django.db import models


class Listing(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    active = models.BooleanField(default=True)
