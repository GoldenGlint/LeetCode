# Exercise 4 — Catalog category filter

**Difficulty:** Beginner · Suggested time: 10–20 minutes

## Bug report

The catalog endpoint returns all active listings even when the shopper chooses a category.

Example: a shopper filters for electronics but books still appear.

## Expected behavior

- Without a category, return every active listing.
- With a category, return only active listings in that exact category.
- A nonexistent category returns an empty list.
- Inactive listings never appear.
- Preserve the response format and ID order.

## Start

Run from the amazon folder:

```powershell
python manage.py test catalog -v 2
```

There are six tests. Three should initially fail.

Read one failing test, follow its GET request through urls.py to the view, and check how the filter is applied. The tests use direct requests and explicitly named actual and expected values.
