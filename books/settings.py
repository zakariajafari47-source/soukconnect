import os
import secrets
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
ROOT = Path(os.environ.get("BOOKS_HOME", BASE / "books-data")).resolve()
ROOT.mkdir(parents=True, exist_ok=True, mode=0o700)
LOCAL = os.getenv("BOOKS_LOCAL", "1") == "1"
SECRET_KEY = os.getenv("BOOKS_SECRET")
if not SECRET_KEY and LOCAL:
    key = ROOT / "key"
    if not key.exists():
        with key.open("x") as f:
            f.write(secrets.token_urlsafe(64))
    SECRET_KEY = key.read_text()
if not SECRET_KEY:
    raise RuntimeError("Set BOOKS_SECRET")
ALLOWED_HOSTS = (
    ["127.0.0.1", "localhost", "[::1]"] if LOCAL else os.environ["BOOKS_HOST"].split(",")
)
DEBUG = False
SESSION_COOKIE_SECURE = CSRF_COOKIE_SECURE = SECURE_SSL_REDIRECT = not LOCAL
SECURE_HSTS_SECONDS = 0 if LOCAL else 86400
SESSION_COOKIE_NAME = "books_session"
CSRF_COOKIE_NAME = "books_csrf"
SESSION_COOKIE_AGE = 7 * 86400
SESSION_COOKIE_SAMESITE = "Strict"
PASSWORD_RESET_TIMEOUT = 3600
VERIFY = os.getenv("BOOKS_VERIFY", "1") == "1"
INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "books",
]
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ROOT / "books.sqlite3",
        "OPTIONS": {"transaction_mode": "IMMEDIATE", "timeout": 15},
    }
}
ROOT_URLCONF = "books.urls"
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "books.urls.headers",
]
STATIC_ROOT = None
WHITENOISE_ROOT = BASE / "books" / "static"
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation." + v}
    for v in (
        "MinimumLengthValidator",
        "CommonPasswordValidator",
        "NumericPasswordValidator",
        "UserAttributeSimilarityValidator",
    )
]
TIME_ZONE = "Africa/Casablanca"
USE_TZ = True
EMAIL_HOST = os.getenv("SMTP_HOST", "")
EMAIL_PORT = int(os.getenv("SMTP_PORT", "587"))
EMAIL_HOST_USER = os.getenv("SMTP_USER", "")
EMAIL_HOST_PASSWORD = os.getenv("SMTP_PASSWORD", "")
EMAIL_USE_TLS = True
EMAIL_TIMEOUT = 10
DEFAULT_FROM_EMAIL = os.getenv("SMTP_FROM", "books@localhost")
ORIGIN = os.getenv("BOOKS_ORIGIN", "http://127.0.0.1:8100").rstrip("/")
if not LOCAL and (not EMAIL_HOST or not ORIGIN.startswith("https://")):
    raise RuntimeError("Configure SMTP_HOST and HTTPS BOOKS_ORIGIN")
RETENTION = max(1, int(os.getenv("BOOKS_RETENTION", "7")))
