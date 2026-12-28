# Exercise 2 — Cancelling a larger order under-restores stock

**Difficulty:** Intermediate · **Suggested time:** 30–40 minutes

## Report

Cancelling a pending order should return all previously reserved units to inventory. The cancellation status updates correctly, and orders with exactly one unit work, but orders containing more units leave stock lower than expected.

## Example

A mouse has 10 available units after an order has reserved 4. Cancelling the order should leave 14 available units, not 11.

Inventory here represents stock remaining after reservation; do not subtract it again when reproducing the issue.

## Acceptance criteria

- Every order line restores exactly the number of units originally reserved.
- Multiple order lines work, including lines for the same item.
- Cancelling again must not restore inventory twice.
- Shipped orders cannot be cancelled and produce 409.
- A missing order produces 404.
- Existing order detail behavior remains unchanged.

## Start

```bash
python manage.py test orders -v 2
```

Follow the request from the URL through any other modules it calls. Keep all existing tests unchanged.
