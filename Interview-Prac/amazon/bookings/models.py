from django.db import models


class Room(models.Model):
    name = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField(default=1)
    active = models.BooleanField(default=True)


class Reservation(models.Model):
    class Status(models.TextChoices):
        CONFIRMED = "confirmed"
        CANCELLED = "cancelled"

    room = models.ForeignKey(Room, related_name="reservations", on_delete=models.CASCADE)
    start = models.DateField()
    end = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices,
                              default=Status.CONFIRMED)
