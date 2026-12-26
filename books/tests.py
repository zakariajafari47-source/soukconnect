import io
import secrets
import tempfile
from datetime import timedelta
from pathlib import Path

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError, transaction
from django.test import Client, TestCase, override_settings
from django.utils.timezone import now
from PIL import Image

from .market import fold
from .models import (
    Audit,
    Category,
    Favorite,
    History,
    Listing,
    Message,
    Notice,
    Profile,
    Purchase,
    Report,
    Review,
)


def photo():
    f = io.BytesIO()
    Image.new("RGB", (50, 60), "red").save(f, "PNG")
    return SimpleUploadedFile("a.png", f.getvalue(), "image/png")


@override_settings(
    VERIFY=True, EMAIL_HOST="", PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"]
)
class BooksTest(TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        ctx = override_settings(ROOT=self.root)
        ctx.enable()
        self.addCleanup(ctx.disable)
        self.buyer, self.seller, self.outsider, self.admin = [Client() for _ in range(4)]
        for i, c in enumerate([self.buyer, self.seller, self.outsider, self.admin]):
            person = User.objects.create_user(
                f"reader{i}@example.com", first_name=f"Reader {i}", is_superuser=i == 3
            )
            Profile.objects.create(owner=person, city="Rabat", verified=True)
            c.force_login(person)
        self.cat = Category.objects.create(fr="Romans", en="Fiction", ar="روايات")
        self.fields = {
            "title": "Les Misérables",
            "author": "Victor Hugo",
            "description": "Paris",
            "condition": 1,
            "price": "56.20",
            "category": self.cat.pk,
        }
        self.i = self.post(self.seller, "save", **self.fields)["id"]

    def post(self, c, op, code=200, **d):
        r = c.post("/api/" + op, d)
        self.assertEqual(r.status_code, code, (op, r.content[:200]))
        return r.json()

    def request(self):
        t = self.post(self.buyer, "request", id=self.i)["id"]
        return {"id": t, "purchase": Purchase.objects.get(thread_id=t, state="pending").pk}

    def test_registration_feedback(self):
        d = {"email": "example.reader@example.com", "name": "Example Reader", "city": "Rabat"}
        for value, code in [
            ("tiny", "passwordLength"),
            ("9" * 129, "passwordLength"),
            (" " * 10, "passwordBlank"),
            ("١٢٣٤٥٦٧٨٩", "passwordNumeric"),
            ("password", "passwordCommon"),
            ("Example Reader1", "passwordSimilar"),
        ]:
            with self.subTest(reason=code):
                result = self.post(self.client, "register", 400, password=value, **d)
                self.assertEqual(result["error"], code)
        self.assertFalse(User.objects.filter(username=d["email"]).exists())
        self.post(self.client, "register", password=secrets.token_urlsafe(18), **d)

    def test_register_verify_reset(self):
        c = Client()
        password = secrets.token_hex(16)
        d = {"email": "new@example.com", "password": password}
        self.post(c, "register", name="New user", city="Tanger", lang="ar", **d)
        self.post(c, "login", 400, **d)

        def token(kind):
            body = next((self.root / "mail").glob("*.txt"))
            value = body.read_text(encoding="utf8").split("#" + kind + "/")[1]
            body.unlink()
            return value

        key = token("verify")
        self.post(c, "verify", token=key)
        self.post(c, "verify", 400, token=key)
        self.post(c, "login", **d)
        self.post(c, "recover", email=d["email"])
        new = secrets.token_hex(16)
        key = token("reset")
        self.post(c, "reset", token=key, password=new)
        self.post(c, "reset", 400, token=key, password=new)
        self.assertIsNone(c.get("/api/init").json()["me"])
        self.post(c, "login", 400, **d)
        self.post(c, "login", email=d["email"], password=new)
        self.post(c, "profile", name="New", city="Casa", mute=["message"])
        self.post(c, "password", current=new, password=password)
        self.post(c, "deactivate", current=password)
        self.assertIsNone(c.get("/api/init").json()["me"])

    def test_security(self):
        c = Client(enforce_csrf_checks=True)
        self.assertEqual(c.post("/api/register", {}).status_code, 403)
        self.post(Client(), "favorite", 403, id=self.i)
        self.post(self.outsider, "pause", 404, id=self.i)
        self.post(self.outsider, "hide", 403, id=self.i)
        self.assertEqual(self.seller.get("/api/board").status_code, 403)
        self.post(self.seller, "request", 400, id=self.i)
        self.post(self.seller, "save", 400, **{**self.fields, "price": "-2"})
        self.post(
            self.seller, "save", 400, **self.fields, images=SimpleUploadedFile("a.png", b"bad")
        )
        self.assertEqual(Listing.objects.count(), 1)

    def test_search_images_and_favorites(self):
        self.assertEqual(fold("Été"), "ete")
        self.post(self.seller, "save", id=self.i, **self.fields, images=[photo(), photo()])
        info = self.buyer.get("/api/detail", {"id": self.i}).json()
        files = info["book"]["images"]
        self.assertEqual(len(files), 2)
        self.assertNotIn("email", info["seller"])
        self.post(self.seller, "save", id=self.i, **self.fields, remove=files[:1])
        self.assertEqual(self.client.get("/photos/" + files[0]).status_code, 404)
        for q in ["miserabls", "victor moins de 60 dh", "روايات", "Rabat"]:
            self.assertEqual(
                self.client.get(
                    "/api/catalog", {"q": q, "condition": 1, "city": "Rabat", "min": 50, "max": 60}
                ).json()["total"],
                1,
            )
        self.post(self.buyer, "favorite", id=self.i)
        self.assertEqual(Favorite.objects.count(), 1)
        self.post(self.seller, "pause", id=self.i)
        self.assertTrue(Notice.objects.filter(event="availability").exists())
        self.post(self.seller, "publish", id=self.i)
        self.post(self.buyer, "favorite", id=self.i)
        self.assertEqual(Favorite.objects.count(), 0)
        self.post(self.seller, "delete", id=self.i)
        self.assertEqual(self.client.get("/api/catalog").json()["total"], 0)

    def test_messages(self):
        t = self.request()["id"]
        self.post(self.buyer, "send", id=t, body="hello", photo=photo())
        m = Message.objects.get()
        self.assertEqual(self.outsider.get("/api/conversation", {"id": t}).status_code, 403)
        self.assertEqual(self.outsider.get("/photos/" + m.photo).status_code, 404)
        response = self.seller.get("/photos/" + m.photo)
        self.assertEqual(response.status_code, 200)
        response.close()
        self.post(self.outsider, "send", 403, id=t, body="no")
        self.post(self.outsider, "report", 403, kind="message", id=m.pk, reason="bad")
        self.post(self.seller, "report", kind="message", id=m.pk, reason="bad")
        self.assertEqual(self.seller.get("/api/counts").json()["unread"], 1)
        self.assertTrue(self.seller.get("/api/threads", {"q": "hello"}).json()["threads"])
        self.post(self.seller, "seen", id=t, last=m.pk)
        self.assertEqual(self.seller.get("/api/counts").json()["unread"], 0)
        self.post(self.seller, "read")
        self.assertEqual(self.seller.get("/api/counts").json()["alerts"], 0)

    def test_sale(self):
        d = self.request()
        self.post(self.buyer, "request", 409, id=self.i)
        rival = self.post(self.outsider, "request", id=self.i)["id"]
        self.post(self.buyer, "accept", 400, **d)
        self.post(self.seller, "accept", **d)
        self.assertEqual(Purchase.objects.get(thread_id=rival).state, "refused")
        with self.assertRaises(IntegrityError), transaction.atomic():
            Purchase.objects.filter(thread_id=rival).update(state="accepted")
        self.post(
            self.buyer,
            "propose",
            **d,
            date=(now() + timedelta(days=2)).isoformat(),
            place="Library",
        )
        mid = Purchase.objects.get(pk=d["purchase"]).meeting_set.get().pk
        self.post(self.buyer, "agree", 400, **d, meeting=mid)
        self.post(self.seller, "agree", **d, meeting=mid)
        self.post(self.seller, "confirm", **d)
        self.assertEqual(Purchase.objects.get(pk=d["purchase"]).state, "accepted")
        self.post(self.buyer, "review", 400, **d, stars=5, body="good")
        self.post(self.buyer, "confirm", **d)
        self.assertEqual(Listing.objects.get().state, "sold")
        self.assertEqual(History.objects.filter(purchase_id=d["purchase"]).count(), 5)
        self.post(self.seller, "review", 400, **d, stars=5, body="good")
        self.post(self.buyer, "review", **d, stars=5, body="good")
        self.post(self.buyer, "review", 409, **d, stars=5, body="good")
        self.post(self.admin, "hideReview", id=Review.objects.get().pk)
        self.assertTrue(Review.objects.get().hidden)

    def test_cancel_refuse(self):
        self.post(self.buyer, "cancel", **self.request())
        self.post(self.seller, "refuse", **self.request())
        self.assertEqual(Listing.objects.get().state, "available")

    def test_moderate(self):
        self.post(self.buyer, "report", id=self.i, kind="listing", reason="wrong")
        self.post(self.admin, "hide", id=self.i)
        self.post(self.admin, "resolve", id=Report.objects.get().pk, decision="removed")
        self.assertEqual(self.client.get("/api/catalog").json()["total"], 0)
        self.post(self.admin, "restore", id=self.i)
        self.post(self.admin, "save", **{**self.fields, "description": "telegram"})
        self.assertTrue(Report.objects.filter(reason="keyword").exists())
        uid = Listing.objects.get(pk=self.i).owner_id
        self.post(self.admin, "suspend", id=uid)
        self.assertIsNone(self.seller.get("/api/init").json()["me"])
        self.post(self.admin, "activate", id=uid)
        self.assertEqual(self.admin.get("/api/board").json()["stats"]["active"], 4)
        self.assertTrue(Audit.objects.filter(action="resolve").exists())
        self.post(self.admin, "drop", 409, id=self.cat.pk)

    def test_throttle(self):
        for _ in range(12):
            self.post(self.client, "recover", email="unknown@example.com")
        self.assertEqual(
            self.post(self.client, "recover", 400, email="unknown@example.com")["error"], "limited"
        )
