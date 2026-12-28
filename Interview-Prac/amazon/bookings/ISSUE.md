# Exercise 3 — Unavailable rooms returned in a booking search

**Difficulty:** OA-style · **Suggested time:** 40–60 minutes

## Report

The search endpoint sometimes returns rooms that already have a confirmed reservation overlapping the requested travel dates. Some bookings are correctly detected; others are missed.

## Endpoint

`GET /bookings/availability/?start=2027-02-10&end=2027-02-15&guests=2`

Dates describe a half-open stay: check-in is included, checkout is not. For example, a guest who checks out on February 10 does not prevent a different guest checking in on February 10.

## Acceptance criteria

- Return only active rooms large enough for the guest count.
- Never return a room with a confirmed reservation overlapping any night in the requested stay.
- Back-to-back bookings with equal checkout/check-in dates are valid.
- Cancelled reservations do not block availability.
- Invalid dates, nonpositive guests and end dates not after start return 400.
- Preserve the endpoint's response shape and sort order.

## Start

```bash
python manage.py test bookings -v 2
```

Navigate the repository, reproduce the issue, diagnose the root cause, and make the smallest change consistent with the contract. You may use an AI assistant as a collaborator.
