# Exercise 5 — Borrower's active loans

**Difficulty:** Beginner to intermediate · Suggested time: 15–25 minutes

## Bug report

The library endpoint is supposed to return a specific borrower's active loans, but sometimes it shows loans belonging to someone else. Borrowers without loans can also see unexpected results.

## Expected behavior

- GET /lending/borrowers/<borrower_id>/loans/ returns that borrower's unreturned loans only.
- Returned loans are excluded.
- A borrower without active loans receives an empty list.
- An unknown borrower ID returns 404.
- Keep the response fields and ID order unchanged.

## Start

```powershell
python manage.py test lending -v 2
```

There are six tests; three should initially fail.

Draw the Borrower, Book and Loan tables if needed. Then follow one failing test's URL into the view and check the database query.
