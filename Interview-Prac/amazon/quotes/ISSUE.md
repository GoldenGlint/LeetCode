# Exercise 6 — Shipping quote calculation

**Difficulty:** Intermediate · Suggested time: 20–30 minutes

## Bug report

Customers who choose express shipping sometimes receive an incorrect quote when their cart is large enough for free standard shipping.

## Expected behavior

All prices are stored in integer cents.

- Subtotal = product price × quantity.
- Standard shipping costs 500 cents unless the subtotal is at least 5000 cents, in which case it is free.
- Express shipping always costs 1200 cents.
- Total = subtotal + shipping.
- Unknown product IDs return 404.
- Invalid or nonpositive quantities and unknown shipping methods return 400.

## Start

```powershell
python manage.py test quotes -v 2
```

There are eight tests; two should initially fail.

First trace the request from the URL through the view. Then follow the function calls and compare the calculations with the rules above.
