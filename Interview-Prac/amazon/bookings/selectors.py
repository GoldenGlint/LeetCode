from .models import Reservation, Room


def available_rooms(start, end, guests):
    eligible = Room.objects.filter(active=True, capacity__gte=guests)

    conflicts = Reservation.objects.filter(
        status=Reservation.Status.CONFIRMED,
        start__lt=end,
        end__gt=start,
    )

    return eligible.exclude(id__in=conflicts.values("room_id")).order_by("id")
