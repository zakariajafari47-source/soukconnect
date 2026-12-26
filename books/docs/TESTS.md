# Verification report

Windows, Python 3.14.11, Django 6.1.4, SQLite and local Chrome. Run from the repository root with the virtual environment active.

```powershell
python -m pip install -r requirements.txt -r requirements-books.txt playwright
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test books
python -m books.browser_test
python -m pytest -q --cov --cov-report=term
ruff check .
ruff format --check .
```

| Run | Observed result |
|---|---|
| Original artisan TP | 203 passed, 95.69% line and branch coverage combined for the soukconnect package only. |
| Books Django runner | 9 test methods passed. Includes password feedback and rejection of numeric, common and overly similar passwords. Includes signed links, reuse prevention, session expiry after password reset, CSRF, throttling, object permissions, images, catalogue, favorites, messages, canceled and refused purchases, unique reservations, reviews and moderation. |
| Chrome with temporary server and independent sessions | Passed. Verified registration errors, generated a password in the browser and signed in with it. Registered and verified two accounts, signed in, published two photos, searched, saved a favorite, requested a book, accepted, messaged, proposed and accepted a meeting, confirmed both sides, posted a review, reported it and hid it. Resolved the report, suspended and reactivated an account and triggered a backup. |
| Layout smoke checks | Home and detail pages fit widths 1440, 768, 390 and 360 CSS pixels. English, French and Arabic checked, including RTL. Desktop and Arabic mobile captures are in this directory. |
| Recovery | Tested in a disposable directory. The CLI authenticated the test admin, received scripted confirmation, restored a modified title, verified SQLite integrity and recorded the restore. |
| Simultaneous acceptance | Two threads with independent database connections attempted to accept different buyers of the same book. One HTTP 200 and one HTTP 400. Exactly one accepted purchase persisted. |

The browser script requires Chrome and a free loopback port 18109. It creates its own data directory, secret, random test password, sample photo and fictional accounts. It resets only that directory. The verification links never leave the machine. The original SonarQube screenshots apply exclusively to the TP package. Books has no separate SonarQube score. No live SMTP delivery, public deployment, large-scale load, independent penetration test, screen reader audit or full device matrix was performed.
