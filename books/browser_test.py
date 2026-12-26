"""Disposable Chrome exercise. Run with python -m books.browser_test."""

import os
import secrets
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch
from urllib.request import urlopen

from PIL import Image
from playwright.sync_api import sync_playwright

ORIGIN = "http://127.0.0.1:18109"


def run(root):
    os.environ.update(
        BOOKS_HOME=str(root),
        BOOKS_ORIGIN=ORIGIN,
        BOOKS_LOCAL="1",
        BOOKS_VERIFY="1",
        SMTP_HOST="",
        DJANGO_SETTINGS_MODULE="books.settings",
    )
    import django

    django.setup()
    from django.contrib.auth.models import User
    from django.core.management import call_command
    from django.db import connections

    from .backups import history
    from .models import Audit, Listing, Review

    pw = secrets.token_urlsafe(24)
    call_command("migrate", verbosity=0)
    call_command("seedbooks")
    call_command("seedbooks", reset_demo=True)
    admin = "admin@example.com"
    User.objects.create_superuser(admin, admin, pw)
    Image.new("RGB", (90, 140), "blue").save(root / "photo.png")
    connections.close_all()
    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "books.asgi:application",
            "--port",
            "18109",
            "--log-level",
            "error",
        ],
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(50):
            try:
                with urlopen(ORIGIN, timeout=2) as res:
                    assert res.status == 200
                break
            except OSError:
                time.sleep(0.2)
        else:
            raise RuntimeError("Server unavailable")
        errors = []
        with sync_playwright() as driver:
            browser = driver.chromium.launch(channel=os.getenv("BOOKS_BROWSER", "chrome"))

            def page():
                p = browser.new_page()
                p.set_default_timeout(6500)
                p.on("pageerror", lambda e: errors.append(e.message))
                p.on("dialog", lambda dialog: dialog.accept())
                p.on(
                    "response",
                    lambda r: (
                        print("HTTP", r.status, r.url.split("?")[0]) if r.status >= 400 else None
                    ),
                )
                p.goto(ORIGIN, wait_until="networkidle")
                return p

            seller, buyer, staff = page(), page(), page()
            for width, lang in [(1440, "fr"), (768, "en"), (390, "ar"), (360, "fr")]:
                buyer.set_viewport_size({"width": width, "height": 850})
                buyer.select_option("#lang", lang)
                buyer.wait_for_selector("article")
                assert buyer.locator("html").get_attribute("dir") == (
                    "rtl" if lang == "ar" else "ltr"
                )
                assert buyer.evaluate("document.body.scrollWidth<=innerWidth")
                buyer.locator("article a").first.click()
                buyer.wait_for_selector(".detail")
                assert buyer.evaluate("document.body.scrollWidth<=innerWidth")
                buyer.locator("header .brand").click()
                buyer.wait_for_selector(".hero")

            def submit(p, op, **fields):
                target = p.locator(f'[data-op="{op}"]').first
                for name, value in fields.items():
                    target.locator(f'[name="{name}"]').fill(value)
                target.locator("button.primary").click()

            def click(p, act):
                p.locator(f'[data-act="{act}"]').first.click()

            def go(p, target):
                p.evaluate("v=>location.hash=v", target)

            def signin(p, email, secret=pw):
                go(p, "login")
                submit(p, "login", email=email, password=secret)
                p.wait_for_selector("#notices", state="attached")

            for p, name in [(seller, "seller"), (buyer, "buyer")]:
                email = name + "@example.com"
                go(p, "register")
                secret = pw
                if name == "buyer":
                    submit(
                        p, "register", email=email, password="123456789", name=name, city="Rabat"
                    )
                    p.get_by_text("Ce mot de passe ne contient", exact=False).wait_for()
                    submit(p, "register", password="password")
                    p.get_by_text("Ce mot de passe est trop courant", exact=False).wait_for()
                    click(p, "generatePassword")
                    secret = p.input_value('[name="password"]')
                    assert len(secret) == 22
                    click(p, "togglePassword")
                    assert p.locator('[name="password"]').get_attribute("type") == "text"
                    click(p, "togglePassword")
                    submit(p, "register")
                else:
                    submit(p, "register", email=email, password=pw, name=name, city="Rabat")
                p.wait_for_selector('[data-op="login"]')
                mail = next((root / "mail").glob("*.txt"))
                p.goto(mail.read_text(encoding="utf8").splitlines()[-1])
                mail.unlink()
                submit(p, "verify")
                p.wait_for_selector('[data-op="login"]')
                signin(p, email, secret)
            print("Responsive + verified sign-in OK")
            go(seller, "sell")
            seller.set_input_files("[name=images]", [root / "photo.png", root / "photo.png"])
            submit(
                seller,
                "save",
                title="TestAtlas",
                author="Test Author",
                description="Morocco",
                price="25",
            )
            seller.wait_for_selector(".detail")
            assert seller.locator(".previews img").count() == 2
            submit(buyer, "search", q="TestAtlas")
            buyer.locator("article a").first.click()
            click(buyer, "favorite")
            buyer.wait_for_selector(".liked")
            click(buyer, "request")
            buyer.wait_for_selector("#chat")
            go(seller, "threads")
            seller.locator("a.line").first.click()
            click(seller, "accept")
            seller.wait_for_selector('[data-op="propose"]')
            buyer.reload(wait_until="networkidle")
            submit(buyer, "send", body="Meet at the library?")
            buyer.wait_for_selector(".bubble")
            seller.reload(wait_until="networkidle")
            seller.wait_for_selector(".bubble")
            date = (datetime.now() + timedelta(days=3)).strftime("%Y-%m-%dT13:00")
            submit(seller, "propose", date=date, place="Library")
            seller.wait_for_selector("#chat p")
            buyer.reload(wait_until="networkidle")
            click(buyer, "agree")
            buyer.wait_for_selector('[data-act="agree"]', state="detached")
            click(buyer, "confirm")
            buyer.wait_for_selector('[data-act="confirm"]', state="detached")
            seller.reload(wait_until="networkidle")
            click(seller, "confirm")
            seller.wait_for_selector('[data-act="confirm"]', state="detached")
            buyer.reload(wait_until="networkidle")
            submit(buyer, "review", body="Very good")
            buyer.wait_for_selector('[data-op="review"]', state="detached")

            print("Listing, search, request, chat, meeting, completion and review OK")
            buyer.locator("h2 a").first.click()
            buyer.locator('[data-kind="review"]').first.click()
            submit(buyer, "report", reason="Review check")
            buyer.wait_for_selector("dialog", state="hidden")
            signin(staff, admin)
            go(staff, "board")
            click(staff, "hideReview")
            staff.wait_for_selector('[data-act="restoreReview"]', state="attached")
            staff.wait_for_function(
                """()=>document.querySelectorAll('[data-act="restoreReview"]').length==2"""
            )
            staff.wait_for_selector('[data-op="resolve"]')
            submit(staff, "resolve", decision="Hidden")
            staff.wait_for_function(
                """()=>document.querySelector(".stats")&&!document.querySelector('[data-op="resolve"]')"""
            )
            click(staff, "suspend")
            click(staff, "activate")
            staff.wait_for_function(
                """()=>document.querySelector(".stats")&&!document.querySelector('[data-act="activate"]')"""
            )
            count = len(history())
            click(staff, "backup")
            staff.wait_for_function(
                "n=>document.querySelectorAll('form[action^=\"/backup/\"]').length>n", arg=count
            )
            assert not errors, errors
            browser.close()
    finally:
        proc.terminate()
        proc.wait(timeout=12)
    assert Review.objects.filter(body="Very good", hidden=True).exists()
    name = history()[0]
    Listing.objects.filter(title="TestAtlas").update(title="Changed")
    with (
        patch("books.management.commands.restorebooks.getpass", return_value=pw),
        patch("builtins.input", return_value="RESTORE"),
    ):
        call_command("restorebooks", name, admin=admin)
    assert Listing.objects.filter(title="TestAtlas").exists()
    assert Audit.objects.filter(action="restore").exists()
    connections.close_all()
    print("Moderation, backup and offline restore OK")
    # Exercise two seller decisions against the same real SQLite file.
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier

    from django.test import Client

    from .models import Purchase, Thread

    book = Listing.objects.get(title="Dune")
    clients = []
    for buyer in User.objects.exclude(id=book.owner_id)[:2]:
        t = Thread.objects.create(buyer=buyer, listing=book)
        order = Purchase.objects.create(thread=t, listing=book, price=book.price)
        c = Client(HTTP_HOST="localhost")
        c.force_login(book.owner)
        clients.append((c, t.pk, order.pk))
    barrier = Barrier(2)

    def accept(args):
        client, thread, pk = args
        try:
            barrier.wait(timeout=10)
            return client.post("/api/accept", {"id": thread, "purchase": pk}).status_code
        finally:
            connections.close_all()

    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sorted(pool.map(accept, clients)) == [200, 400]
    assert Purchase.objects.filter(listing=book, state="accepted").count() == 1
    print("Concurrent acceptance OK")
    connections.close_all()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        run(Path(folder))
