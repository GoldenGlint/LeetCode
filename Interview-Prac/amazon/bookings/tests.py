from datetime import date
from django.test import TestCase
from django.urls import reverse
from .models import Reservation, Room


class AvailabilityTests(TestCase):
    def setUp(self):
        self.room = Room.objects.create(name="Maple", capacity=4)
        self.other = Room.objects.create(name="Birch", capacity=4)

    def reserve(self, start, end, status=Reservation.Status.CONFIRMED):
        return Reservation.objects.create(
            room=self.room, start=date.fromisoformat(start),
            end=date.fromisoformat(end), status=status
        )

    def search(self, start="2027-02-10", end="2027-02-15", guests=2):
        return self.client.get(reverse("availability"), {
            "start": start, "end": end, "guests": guests,
        })

    def room_ids(self, **kwargs):
        response = self.search(**kwargs)
        self.assertEqual(response.status_code, 200)
        return [room["id"] for room in response.json()["rooms"]]

    def test_empty_calendar(self):
        self.assertEqual(self.room_ids(), [self.room.id, self.other.id])

    def test_booking_inside_requested_interval(self):
        self.reserve("2027-02-11", "2027-02-13")
        self.assertEqual(self.room_ids(), [self.other.id])

    def test_overlap_on_left(self):
        self.reserve("2027-02-08", "2027-02-12")
        self.assertEqual(self.room_ids(), [self.other.id])

    def test_overlap_on_right(self):
        self.reserve("2027-02-13", "2027-02-18")
        self.assertEqual(self.room_ids(), [self.other.id])

    def test_request_inside_existing_booking(self):
        self.reserve("2027-02-08", "2027-02-18")
        self.assertEqual(self.room_ids(), [self.other.id])

    def test_back_to_back_bookings_allowed(self):
        self.reserve("2027-02-08", "2027-02-10")
        self.reserve("2027-02-15", "2027-02-17")
        self.assertEqual(self.room_ids(), [self.room.id, self.other.id])

    def test_cancelled_booking_does_not_block(self):
        self.reserve("2027-02-11", "2027-02-13", Reservation.Status.CANCELLED)
        self.assertEqual(self.room_ids(), [self.room.id, self.other.id])

    def test_capacity_and_active_filter(self):
        Room.objects.create(name="Tiny", capacity=1)
        Room.objects.create(name="Closed", capacity=10, active=False)
        self.assertEqual(self.room_ids(guests=3), [self.room.id, self.other.id])

    def test_bad_dates_and_guests(self):
        for params in [
            {"start": "invalid"},
            {"end": "2027-02-10"},
            {"guests": "not a number"},
            {"guests": 0},
        ]:
            with self.subTest(params=params):
                self.assertEqual(self.search(**params).status_code, 400)
