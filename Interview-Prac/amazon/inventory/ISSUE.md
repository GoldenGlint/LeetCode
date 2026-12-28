# Exercise 1 — Restocking does not persist

**Difficulty:** Beginner · **Suggested time:** 20–30 minutes (untimed if you're learning Django)

## Report

Warehouse staff can add stock to an existing product. The restock endpoint returns the expected updated quantity, but when the staff member loads the product details afterward, the stock has reverted to its old value.

## Reproduction

A product starts with 5 units.

1. POST `/inventory/products/<product_id>/restock/` with quantity=3 (form data).
2. The response correctly shows 8 units.
3. GET `/inventory/products/<product_id>/` returns 5 units instead of 8.

A second successful restock should add to the previously updated stock.

## Acceptance criteria

- A valid restock returns the updated stock and that change is visible on subsequent requests.
- Two restocks accumulate correctly.
- Invalid or nonpositive quantities are rejected with 400 without changing inventory.
- Missing product IDs return 404.
- Existing read endpoints continue to work.

## Start

```bash
python manage.py test inventory -v 2
```

Find the failing assertions, and then follow the restock route to the code that handles it.

Do not change the tests. A small application code fix is sufficient. If you feel lost, ask your AI assistant to explain the route and request flow before asking for a diagnosis.
