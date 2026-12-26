# SoukConnect for Books

French-first Moroccan peer-to-peer book exchange. Listings are priced in MAD. Buyers and sellers agree in private, meet locally and both confirm the exchange. Payment and shipping are outside this application.

![French desktop storefront](docs/store.jpg)

[Arabic mobile preview](docs/arabic.jpg) · [API](docs/API.md) · [Modèles et cahier des charges](docs/ACADEMIE.md) · [Soutenance](docs/SOUTENANCE.md) · [Tests](docs/TESTS.md) · [Acheteur](docs/ACHETEUR.md) · [Vendeur](docs/VENDEUR.md) · [Administration](docs/ADMIN.md)

## Install on Windows

From the repository root with Python 3.14, run in PowerShell. The existing virtual environment on the development laptop already has the packages installed. On a new machine use the following commands.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-books.txt
.\.venv\Scripts\python.exe manage.py startbooks --demo
```

Open [SoukConnect for Books](http://127.0.0.1:8100). Start only one process per database. Ctrl+C stops the terminal server. To restart the prepared laptop, use the last command in C:\dev\soukconnect-m114. On Linux use python3 -m venv .venv and .venv/bin/python instead of the Windows executable. No Node build, remote font, model, card, paid map, cloud database or subscription is required.

Startup applies migrations and optionally seeds an empty database. A new demo contains 16 available titles, 5 fictional, passwordless Moroccan profiles, 5 historical transactions with feedback and notices, 6 categories and local illustrated covers. Demo accounts cannot sign in or respond. Create two verified accounts in separate browser profiles to demonstrate the workflow. To reset an exclusively fictional catalogue, stop the server and run `python manage.py seedbooks --reset-demo`. It refuses databases with other accounts. To start clean without deleting anything set BOOKS_HOME to a new private folder and run `python manage.py startbooks` without --demo. This initializes categories only.

## Operator setup

After migrations, in another activated terminal, use `python manage.py booksadmin your-address@example.org` with a fresh email you control. Enter a unique password twice at the private prompts. Sign in, open the profile, then Administration. No default administrator or shared credentials exist. The command requires trusted filesystem access. The database, files, logs and backups must remain private to the operator.

Local verification and recovery links are one-hour signed URLs saved as plain text in books-data/mail when SMTP_HOST is unset. Read the matching file privately, open the final line in the correct browser profile and confirm. Remove the message after use. Anyone with filesystem access to this folder can use pending links. Never host this folder. Development mode is intended only for trusted local testing. Notification preferences control in-app events. Transactional mail covers account verification and recovery only.

## Configuration and deployment

| Environment | Default and purpose |
|---|---|
| BOOKS_HOME | books-data in the checkout, ignored by Git. Contains books.sqlite3, key, photos, backups and mail. Use a persistent private volume. |
| BOOKS_LOCAL | 1 limits allowed hosts to loopback. 0 enables secure cookies, HTTPS redirection and HSTS and requires deployment configuration. |
| BOOKS_SECRET | Generated locally on first start. Supply a unique long random secret from private environment storage in production. |
| BOOKS_HOST, BOOKS_ORIGIN | Comma-separated allowed hosts outside local mode and canonical origin for links. Local origin is http://127.0.0.1:8100. |
| BOOKS_VERIFY | 1 requires verification. 0 is intended for isolated practice only. |
| SMTP_HOST, SMTP_PORT, SMTP_FROM, SMTP_USER, SMTP_PASSWORD | STARTTLS mail server, port 587 by default. Never commit passwords. |
| BOOKS_RETENTION | Keep the most recent 7 snapshots by default, minimum 1. |
| BOOKS_BROWSER | Optional Playwright browser channel for tests, defaults to chrome. |

For a controlled deployment provision a persistent private directory, HTTPS, SMTP and a process supervisor. With the above production settings run `python manage.py migrate`, `python manage.py check --deploy` and `python -m uvicorn books.asgi:application --host 127.0.0.1 --port 8100 --proxy-headers --forwarded-allow-ips 127.0.0.1`. Put an HTTPS reverse proxy on the same host, overwrite forwarded headers, restrict requests to 32 MiB and limit connections. Use a fresh clean home, initialize categories through Administration and keep the single worker. Treat this as a classroom deployment until independent security, privacy, usability and load reviews have taken place. No public hosting was configured. SMTP and TLS were not exercised.

## Architecture decision

The M114 shop has a required FastAPI contract, in-memory artisan orders, pricing and delivery, and an extractive FAQ with optional Ollama. Exchanging a secondhand book in person has different invariants. Keep the TP intact and implement a sibling bounded context in this repository. Neither service reads the other's cookies, transactions or data.

Use Python 3.12+, Django 6, SQLite with IMMEDIATE transactions and a partial unique index for exclusive reservations. Django supplies migrations, authentication, sessions, CSRF and mail. A same-origin JSON API serves a browser client written in ES modules. Short polling avoids an extra broker on the student's Windows laptop. Use Pillow to re-encode local uploads. Use local recommendations and original vector illustrations to avoid fees and network dependencies. Separate commands and tests keep the TP runnable independently.


## Repository map and data

- manage.py and requirements-books.txt are the CLI and runtime dependency list. books/asgi.py starts Django and checks daily backups at startup and every 30 minutes.
- settings.py defines local and deployment configuration. urls.py dispatches JSON commands, checks CSRF via middleware and authorizes file routes. accounts.py, common.py, market.py, trade.py and control.py implement domain operations.
- models.py and migrations/ are the schema source. [SQLite DDL](schema.sql) records the initial application migration for inspection. Always migrate through Django. The [data model](docs/ACADEMIE.md) describes relationships and constraints.
- static/ contains CSS, translations, SVG identity and JavaScript. index.html hosts the client. No third-party analytics or external scripts. The mobile and desktop screenshots are captured from the running app.
- management/commands handles startup, demo, admin and offline restore. tests.py and browser_test.py run separately from the original TP suite.

## Decisions, safeguards and boundaries

The application authenticates via the lowercase email stored as a unique username. Django hashes passwords and persists sessions. Signed, purpose-bound verification and recovery links carry a profile epoch invalidated on use. Password reset invalidates sessions. Sensitive requests are rate-limited by hashed remote address and action over ten minutes. Use correct proxy settings. CSRF tokens, SameSite cookies, explicit participant checks, ORM queries, escaped dynamic HTML, CSP and server-side image decoding are enforced. JPEG, PNG and WebP uploads are re-encoded without original metadata under unpredictable filenames. Each is limited to 5 MiB and 12 million pixels. Removed files become unreachable through application routes but may remain on disk for recovery. Plan private retention and cleanup, including mail files.

The seller and buyer are inferred from the listing and thread. An IMMEDIATE SQLite transaction encloses each write. Partial unique indexes guard against competing reservations and duplicate open requests. Message updates poll every six seconds while visible. Notifications can be muted per event. Settings allow a global announcement. Admin review is limited to reported message text through the interface. Treat database and backup operators as trusted.

Search folds accents, checks words across nine fields, uses character similarity for longer terms and recognizes simple upper price bounds. SQLite invokes the local matcher per candidate. Favorites inform category recommendations. Guest suggestions use price, popular books use favorite counts and featured books prioritize books in the best two conditions by price. Related books share category or author. The listing helper uses multilingual keyword rules and editable templates. No training, semantic model or external API is involved. Four recent catalogue searches stay in browser storage until cleared or logged out. The original TP Ollama assistant remains a separate service.

Backups use SQLite's online backup API, integrity and foreign key checks and atomic file publication. The administrator downloads snapshots from the dashboard. Restore is deliberately offline and requires both admin authentication and typed confirmation. [Recovery steps](docs/ADMIN.md). Photos require separate storage. SQLite, polling, single-worker uploads and bounded admin/notification lists suit local teaching workloads. Large catalogues would benefit from full-text indexing, additional pagination, queued mail and independent storage. No payment, shipping, dispute resolution after a confirmed reservation, or automatic legal compliance is provided.
