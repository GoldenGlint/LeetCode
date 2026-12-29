# Django debugging practice

Six original exercises for practicing navigation, diagnosis, small fixes and verification. These are not questions from a real Amazon assessment.

You do not need to know Django in advance. Start with exercise 1 only. There is intentionally broken application code in each exercise. The tests describe the intended behavior.

## 1. Setup (once)

From the repository root, open a terminal:

```bash
cd Interview-Prac/amazon
python -m venv .venv
```

Activate the environment:

- Ubuntu/macOS: `source .venv/bin/activate`
- Windows PowerShell: `.venv\Scripts\Activate.ps1` (or use `.venv\Scripts\python.exe` in place of `python`)

If your system calls Python `python3`, use that to create the virtual environment. Use Python 3.10 or newer.

```bash
python -m pip install -r requirements.txt
python manage.py check
```

That's it for the tests! Django creates an isolated test database automatically. You do not need PostgreSQL, a running server, migrations by hand, or a browser.

## 2. Start with one command

```bash
python manage.py test inventory -v 2
```

At the original buggy starting point, there should be **7 tests, 2 failures**. Failures are intentional. The other five tests are useful checks against breaking existing behavior.

Read only [Exercise 1](inventory/ISSUE.md) first. You can ask an AI assistant to help explain what any section of code does, or to provide hints without telling you the fix.

## Django for someone who knows Express and Prisma

| Express/Prisma | Django |
| --- | --- |
| Router | `urls.py` |
| Controller | `views.py` |
| Prisma schema | `models.py` |
| Prisma Client | Django ORM (`Product.objects...`) |
| `req.params.productId` | a view parameter supplied by the matching URL |
| `req.query` | `request.GET` |
| form body in `req.body` | `request.POST` |
| `res.json(...)` | `JsonResponse(...)` |

For example, a request follows this path:

```text
GET /inventory/products/2/
  -> practice/urls.py: include inventory routes
  -> inventory/urls.py: match a route with an integer product_id
  -> inventory/views.py: call the matching view with product_id=2
  -> inventory/models.py: query Product using the ORM
  -> JSON response
```

Django ORM basics (unrelated illustrative objects):

```python
Book.objects.all()                      # QuerySet of all books
Book.objects.get(id=3)                 # one Book instance; may raise DoesNotExist
Book.objects.filter(pages__gt=100)     # QuerySet of matching books
Book.objects.create(title="Example")  # insert a new record
```

A Django model instance is a Python object representing a database row. A QuerySet describes a collection of matching rows.

You don't have to memorize every framework feature. Follow the code from the URL to the function and then to the model or service it calls.

## 3. Debugging workflow

1. Read the issue and explain expected vs. actual behavior.
2. Run just the affected app's tests.
3. Read the failure output. The bottom of each traceback shows the failed assertion.
4. Search for a route or term from the issue using Ctrl+Shift+F in VS Code.
5. Follow function calls to locate the relevant logic.
6. Change as little application code as possible.
7. Rerun that app's tests. Do not edit the tests to make them pass.

Example test syntax:

```python
response = self.client.get("/some-path/")
self.assertEqual(response.status_code, 200)
self.assertEqual(response.json()["count"], 4)
```

This simulates an HTTP request and checks the returned status code and JSON. It does not require a real browser or running server.

## 4. Exercises (one at a time)

| Exercise | Start here | Suggested time | Original test result |
| --- | --- | --- | --- |
| 1: Inventory | [Issue](inventory/ISSUE.md) | 20–30 min, guided | 5 pass / 2 fail |
| 2: Orders | [Issue](orders/ISSUE.md) | 30–40 min, hints | 5 pass / 3 fail |
| 3: Bookings | [Issue](bookings/ISSUE.md) | 40–60 min, timed | 6 pass / 3 fail |
| 4: Catalog | [Issue](catalog/ISSUE.md) | 10–20 min | 3 pass / 3 fail |
| 5: Lending | [Issue](lending/ISSUE.md) | 15–25 min | 3 pass / 3 fail |
| 6: Quotes | [Issue](quotes/ISSUE.md) | 20–30 min | 6 pass / 2 fail |

Run one exercise:

```bash
python manage.py test inventory
python manage.py test orders
python manage.py test bookings
python manage.py test catalog
python manage.py test lending
python manage.py test quotes
```

Only run the full suite after completing all six exercises, since the other apps still contain their original bugs.

```bash
python manage.py test
```

The final target is **44 passing tests**. Solutions are intentionally not included. Each exercise is independent and designed to have a small fix.

## Round 2: start with catalog

If you have already finished the first three exercises, no new setup is required. Activate your existing virtual environment, pull the new commit, then run `python manage.py test catalog -v 2`. Do one exercise at a time. The new tests use direct `self.client.get(...)` calls and avoid nested helpers, so the request flow is easier to follow. Begin with the issue report, choose one failing test, and trace its request.

## 5. Useful debugging commands

```bash
python manage.py test inventory.tests.InventoryTests -v 2
git diff
git status
```

If you have ripgrep installed, `rg "restock"` searches for that term. You can also use VS Code's global search.

Optional: to explore endpoints manually, run `python manage.py migrate` then `python manage.py runserver`. The database will initially be empty; the exercises' automated tests create their own records. Manual exploration isn't necessary.

This project uses plain Django and SQLite, not Django REST Framework. It is a local test-only practice project, not a production service.
