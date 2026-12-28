from .models import Reservation, Room


def available_rooms(start, end, guests):
    eligible = Room.objects.filter(active=True, capacity__gte=guests)

    conflicts = Reservation.objects.filter(
        status=Reservation.Status.CONFIRMED,
        start__gte=start,
        end__lte=end,
    )

    return eligible.exclude(id__in=conflicts.values("room_id")).order_by("id")
