import re
import unicodedata
from decimal import Decimal
from difflib import SequenceMatcher

from django.contrib.auth.models import User
from django.db import connection
from django.db.models import Avg, Count, Q

from .common import config, contact, field, notify, number, one, require, upload
from .models import Category, Favorite, Image, Listing, Report, Review
from .trade import change


def fold(text):
    return "".join(
        c for c in unicodedata.normalize("NFKD", text.lower()) if not unicodedata.combining(c)
    )


def price(v):
    require(re.fullmatch(r"\d{1,6}(?:[.]\d{1,2})?", v))
    return Decimal(v)


def available():
    return Listing.objects.filter(state="available", hidden=False, owner__is_active=True)


def pack(b):
    return {
        "id": b.pk,
        "title": b.title,
        "author": b.author,
        "category": b.category_id,
        "price": b.price,
        "condition": b.condition,
        "state": b.state,
        "hidden": b.hidden,
        "created": b.created,
        "seller": contact(b.owner),
        "cover": b.cover,
        "images": [i.path for i in b.images.all()],
        "isbn": b.isbn,
        "description": b.description,
    }


def cards(q):
    return [pack(b) for b in q.select_related("owner__profile").prefetch_related("images")]


def catalog(u, d):
    q = available()
    mode = d.get("mode")
    if mode == "mine" and u.is_authenticated:
        q = Listing.objects.filter(owner=u).exclude(state="deleted")
    if mode == "favorites" and u.is_authenticated:
        q = Listing.objects.filter(favorite__owner=u, hidden=False, owner__is_active=True).exclude(
            state__in=["deleted", "paused"]
        )
    for key, col in (
        ("seller", "owner_id"),
        ("category", "category_id"),
        ("condition", "condition"),
    ):
        if d.get(key):
            q = q.filter(**{col: number(d, key)})
    for key, col in (("min", "price__gte"), ("max", "price__lte")):
        if d.get(key):
            q = q.filter(**{col: price(d[key])})
    if d.get("city"):
        q = q.filter(owner__profile__city__icontains=field(d, "city", 80))
    s = fold(field(d, "q", 100, True))
    bound = re.search(r"(?:moins de|under|اقل من|<)\s*(\d{1,6})\s*(?:dh|mad|درهم)?", s)
    if bound:
        q = q.filter(price__lte=int(bound[1]))
        s = s.replace(bound[0], "")
    terms = [
        w
        for w in s.split()
        if w
        not in ("un", "des", "livres", "livre", "a", "book", "books", "كتاب", "كتب", "في", "in")
    ]
    require(len(terms) <= 10)
    if terms:

        def matches(*args):
            words = fold(" ".join(args)).split()
            return int(
                all(
                    any(
                        t in w
                        or (
                            4 <= len(t) <= 30
                            and abs(len(t) - len(w)) <= 2
                            and SequenceMatcher(None, t, w).ratio() >= 0.8
                        )
                        for w in words
                    )
                    for t in terms
                )
            )

        connection.ensure_connection()
        connection.connection.create_function("book_match", 9, matches)
        from django.db.models import Func, IntegerField

        q = q.alias(
            found=Func(
                "title",
                "author",
                "isbn",
                "description",
                "owner__profile__city",
                "category__fr",
                "category__en",
                "category__ar",
                "owner__first_name",
                function="book_match",
                output_field=IntegerField(),
            )
        ).filter(found=1)
    order = {"asc": "price", "desc": "-price", "old": "created"}.get(d.get("sort"), "-created")
    start = number(d, "page", 100000) * 12 if d.get("page") else 0
    result = {"books": cards(q.order_by(order, "-id")[start : start + 12]), "total": q.count()}
    if mode == "home":
        popular = q.annotate(likes=Count("favorite")).order_by("-likes", "-id")
        prefs = (
            Favorite.objects.filter(owner=u).values_list("listing__category_id", flat=True)
            if u.is_authenticated
            else []
        )
        picks = (
            popular.filter(category_id__in=prefs).exclude(owner=u).exclude(favorite__owner=u)
            if u.is_authenticated
            else q.order_by("price")
        )
        result.update(
            popular=cards(popular[:5]),
            featured=cards(q.filter(condition__lte=1).order_by("-price")[:5]),
            recommended=cards((picks if picks.exists() else q.order_by("price"))[:5]),
        )
    return result


def seller(pk):
    who = one(User, pk, is_active=True)
    reviews = Review.objects.filter(purchase__listing__owner=who, hidden=False).order_by("-id")
    return {
        "seller": contact(who),
        "rating": reviews.aggregate(v=Avg("stars"))["v"],
        "reviews": list(
            reviews.values("id", "stars", "body", "created", "purchase__thread__buyer__first_name")[
                :50
            ]
        ),
    }


def detail(u, i):
    b = one(Listing, i)
    require(
        b.owner == u
        or (not b.hidden and b.owner.is_active and b.state not in ("paused", "deleted")),
        "missing",
    )
    return {
        "book": pack(b),
        "similar": cards(
            available().filter(Q(category=b.category) | Q(author=b.author)).exclude(pk=i)[:5]
        ),
        **seller(b.owner_id),
    }


def watchers(b):
    for f in b.favorite_set.select_related("owner"):
        notify(f.owner, "availability", b.title)


def cancel_pending(b, u):
    for p in b.purchase_set.filter(state="pending"):
        change(p, u, "refused")


def edit(r, a, d):
    u = r.user
    if a == "favorite":
        b = one(Listing, number(d))
        if Favorite.objects.filter(owner=u, listing=b).delete()[0] == 0:
            require(available().filter(pk=b.pk).exists())
            Favorite.objects.create(owner=u, listing=b)
        return {}
    b = one(Listing, number(d), owner=u) if d.get("id") else Listing(owner=u)
    require(b.state in ("available", "paused") and not b.hidden, "unavailable")
    if a != "save":
        require(b.pk and (a != "publish" or config().publishing))
        b.state = {"pause": "paused", "publish": "available", "delete": "deleted"}[a]
        if a != "publish":
            cancel_pending(b, u)
        b.save()
        watchers(b)
        return {}
    require(config().publishing, "unavailable")
    b.title = field(d, "title")
    b.author = field(d, "author", 120)
    b.description = field(d, "description", 2500)
    b.isbn = field(d, "isbn", 20, True)
    require(not b.isbn or re.fullmatch(r"[0-9Xx -]{10,20}", b.isbn))
    b.price = price(field(d, "price"))
    require(b.price > 0)
    b.condition = number(d, "condition", 3)
    b.category = one(Category, number(d, "category"))
    if b.pk:
        cancel_pending(b, u)
    b.save()
    b.images.filter(path__in=d.getlist("remove")).delete()
    files = r.FILES.getlist("images")
    require(len(files) + b.images.count() <= 6, "imageError")
    for f in files:
        Image.objects.create(listing=b, path=upload(f))
    keywords = config().keywords.lower().split(",")
    if any(k.strip() and k.strip() in (b.title + " " + b.description).lower() for k in keywords):
        Report.objects.get_or_create(listing=b, reason="keyword", decision="")
    return {"id": b.pk}
