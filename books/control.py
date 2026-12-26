from django.contrib.auth.models import User
from django.contrib.sessions.models import Session
from django.db.models import Count
from django.utils.timezone import now

from .backups import history, snapshot
from .common import audit, config, field, notify, number, one, party, profile, require
from .market import cancel_pending, watchers
from .models import Audit, Category, Listing, Message, Purchase, Report, Review


def report(u, d):
    kind = field(d, "kind")
    require(kind in ("account", "listing", "review", "message"))
    target = one(
        {"account": User, "listing": Listing, "review": Review, "message": Message}[kind], number(d)
    )
    if kind == "message":
        party(u, target.thread_id)
    Report.objects.create(reporter=u, reason=field(d, "reason", 500), **{kind: target})
    if (
        kind == "listing"
        and Report.objects.filter(listing__owner=target.owner, reporter__isnull=False)
        .values("reporter")
        .distinct()
        .count()
        >= 3
    ):
        Report.objects.get_or_create(account=target.owner, reason="repeat", decision="")
    return {}


def board(u, d):
    require(u.is_superuser, "denied")
    q = field(d, "q", 70, True)
    users = User.objects.all()
    books = Listing.objects.all()
    reports = Report.objects.filter(decision="")
    stats = {
        "users": users.count(),
        "active": users.filter(is_active=True).count(),
        "suspended": users.filter(is_active=False).count(),
        "listings": books.count(),
        "available": books.filter(state="available", hidden=False, owner__is_active=True).count(),
        "requests": Purchase.objects.count(),
        "completed": Purchase.objects.filter(state="completed").count(),
        "reports": reports.count(),
    }
    return {
        "stats": stats,
        "hiddenReviews": list(Review.objects.filter(hidden=True).values("id", "body")[:100]),
        "users": list(
            users.filter(first_name__icontains=q)
            .annotate(activity=Count("audit"))
            .values(
                "id",
                "first_name",
                "is_active",
                "is_superuser",
                "last_login",
                "activity",
                "profile__city",
            )[:100]
        ),
        "listings": list(
            books.filter(title__icontains=q)
            .exclude(state="deleted")
            .values("id", "title", "hidden", "state")[:100]
        ),
        "reports": [
            {
                **row,
                "content": row["message__body"]
                or row["review__body"]
                or row["listing__title"]
                or row["account__first_name"],
            }
            for row in reports.values(
                "id",
                "reason",
                "listing_id",
                "review_id",
                "message_id",
                "account_id",
                "message__body",
                "review__body",
                "listing__title",
                "account__first_name",
            )[:100]
        ],
        "audit": list(
            Audit.objects.order_by("-id").values("created", "actor_id", "action", "target")[:80]
        ),
        "backups": history(),
        "keywords": config().keywords,
        "publishing": config().publishing,
    }


def manage(u, a, d):
    require(u.is_superuser, "denied")
    key = d.get("id", "")
    if a == "backup":
        key = snapshot()
    elif a == "settings":
        cfg = config()
        cfg.keywords = field(d, "keywords", 500, True)
        cfg.publishing = bool(d.get("publishing"))
        cfg.announcement = field(d, "announcement", 180, True)
        cfg.save()
    elif a == "category":
        c = one(Category, key) if key else Category()
        for lang in ("fr", "en", "ar"):
            setattr(c, lang, field(d, lang, 70))
        c.rank = number(d, "rank", 999)
        c.save()
        key = c.pk
    elif a == "drop":
        one(Category, key).delete()
    elif a in ("suspend", "activate"):
        person = one(User, key, is_superuser=False)
        person.is_active = a == "activate"
        person.save()
        if a == "suspend":
            for session in Session.objects.filter(expire_date__gt=now()).iterator():
                if session.get_decoded().get("_auth_user_id") == str(person.pk):
                    session.delete()
        p = profile(person)
        p.epoch += 1
        p.save()
        notify(person, "account", a)
    elif a in ("hide", "restore", "remove"):
        b = one(Listing, key)
        require(b.state != "deleted")
        b.hidden = a != "restore"
        if a == "remove":
            require(b.state != "reserved")
            b.state = "deleted"
        if b.hidden:
            cancel_pending(b, u)
        b.save()
        notify(b.owner, a, b.title)
        watchers(b)
    elif a in ("hideReview", "restoreReview"):
        review = one(Review, key)
        review.hidden = a == "hideReview"
        review.save()
        notify(review.purchase.thread.buyer, a, review.purchase.listing.title)
    else:
        rep = one(Report, key, decision="")
        rep.decision = field(d, "decision", 500)
        rep.save()
        key = f"{key} {rep.decision}"
    audit(u, a, key)
    return {}
