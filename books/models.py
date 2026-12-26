from django.contrib.auth.models import User
from django.db import models as m
from django.db.models import Q


def user(**kw):
    return m.ForeignKey(User, m.CASCADE, **kw)


class Record(m.Model):
    created = m.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        abstract = True


class Profile(m.Model):
    owner = m.OneToOneField(User, m.CASCADE, related_name="profile")
    city = m.CharField(max_length=80)
    phone = m.CharField(max_length=30, blank=True)
    photo = m.CharField(max_length=60, blank=True)
    verified = m.BooleanField(default=False)
    demo = m.BooleanField(default=False)
    muted = m.JSONField(default=list)
    epoch = m.PositiveIntegerField(default=0)


class Category(m.Model):
    fr = m.CharField(max_length=70, unique=True)
    en = m.CharField(max_length=70)
    ar = m.CharField(max_length=70)
    rank = m.IntegerField(default=0)

    class Meta:
        ordering = ["rank", "pk"]


class Listing(Record):
    owner = user()
    category = m.ForeignKey(Category, m.PROTECT)
    title = m.CharField(max_length=150, db_index=True)
    author = m.CharField(max_length=120)
    isbn = m.CharField(max_length=20, blank=True, db_index=True)
    description = m.TextField()
    price = m.DecimalField(max_digits=8, decimal_places=2)
    condition = m.IntegerField()
    state = m.CharField(max_length=12, default="available", db_index=True)
    hidden = m.BooleanField(default=False)
    cover = m.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            m.CheckConstraint(condition=Q(price__gt=0, condition__range=(0, 3)), name="valid_book")
        ]


class Image(m.Model):
    listing = m.ForeignKey(Listing, m.CASCADE, related_name="images")
    path = m.CharField(max_length=60, unique=True)


class Favorite(Record):
    owner = user()
    listing = m.ForeignKey(Listing, m.CASCADE)

    class Meta:
        unique_together = ("owner", "listing")


class Thread(Record):
    listing = m.ForeignKey(Listing, m.CASCADE)
    buyer = user()

    class Meta:
        unique_together = ("listing", "buyer")


class Purchase(Record):
    thread = m.ForeignKey(Thread, m.CASCADE)
    listing = m.ForeignKey(Listing, m.CASCADE)
    state = m.CharField(max_length=12, default="pending")
    buyer_ok = m.BooleanField(default=False)
    seller_ok = m.BooleanField(default=False)
    price = m.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        constraints = [
            m.UniqueConstraint(
                fields=["listing"],
                condition=Q(state__in=["accepted", "completed"]),
                name="single_sale",
            ),
            m.UniqueConstraint(
                fields=["thread"],
                condition=Q(state__in=["pending", "accepted"]),
                name="one_request",
            ),
        ]


class History(Record):
    purchase = m.ForeignKey(Purchase, m.CASCADE)
    actor = user()
    event = m.CharField(max_length=24)


class Message(Record):
    thread = m.ForeignKey(Thread, m.CASCADE)
    sender = user()
    body = m.TextField()
    photo = m.CharField(max_length=60, blank=True)
    seen = m.BooleanField(default=False)


class Meeting(Record):
    purchase = m.ForeignKey(Purchase, m.CASCADE)
    proposer = user()
    place = m.CharField(max_length=180)
    date = m.DateTimeField()
    state = m.CharField(max_length=12, default="pending")


class Review(Record):
    purchase = m.OneToOneField(Purchase, m.CASCADE, related_name="review")
    stars = m.IntegerField()
    body = m.TextField()
    hidden = m.BooleanField(default=False)

    class Meta:
        constraints = [m.CheckConstraint(condition=Q(stars__range=(1, 5)), name="stars_range")]


class Notice(Record):
    owner = user()
    event = m.CharField(max_length=30)
    detail = m.CharField(max_length=200)
    thread = m.ForeignKey(Thread, m.CASCADE, null=True)
    seen = m.BooleanField(default=False)


class Report(Record):
    reporter = user(null=True)
    listing = m.ForeignKey(Listing, m.CASCADE, null=True)
    review = m.ForeignKey(Review, m.CASCADE, null=True)
    message = m.ForeignKey(Message, m.CASCADE, null=True)
    account = user(null=True, related_name="complaints")
    reason = m.TextField()
    decision = m.TextField(blank=True)


class Audit(Record):
    actor = user(null=True)
    action = m.CharField(max_length=50)
    target = m.CharField(max_length=150)


class Config(m.Model):
    keywords = m.TextField(default="telegram,whatsapp,crypto")
    publishing = m.BooleanField(default=True)
    announcement = m.CharField(max_length=180, blank=True)


class Attempt(Record):
    key = m.CharField(max_length=80, db_index=True)
