from django.db.models import Q
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from .common import contact, field, notify, number, one, party, require, upload
from .models import History, Meeting, Message, Notice, Purchase, Review, Thread


def change(p, u, state):
    t = p.thread
    p.state = state
    p.save()
    History.objects.create(actor=u, purchase=p, event=state)
    for person in (t.buyer, t.listing.owner):
        if person != u or state == "completed":
            notify(person, state, t.listing.title, t)


def trade(r, a, d):
    from .market import available, watchers

    u = r.user
    if a == "read":
        q = Notice.objects.filter(owner=u)
        if d.get("id"):
            q = q.filter(pk=number(d))
        q.update(seen=True)
        return {}
    if a in ("contact", "request"):
        b = one(available(), number(d))
        require(b.owner != u)
        t, _ = Thread.objects.get_or_create(listing=b, buyer=u)
        if a == "request":
            p = Purchase.objects.create(listing=b, thread=t, price=b.price)
            change(p, u, "pending")
        return {"id": t.pk}
    t = party(u, number(d))
    b = t.listing
    buyer = u == t.buyer
    other = b.owner if buyer else t.buyer
    require(other.is_active and not b.hidden and b.state != "deleted", "unavailable")
    if a == "send":
        body = field(d, "body", 2000, True)
        photo = upload(r.FILES["photo"]) if "photo" in r.FILES else ""
        require(body or photo)
        Message.objects.create(thread=t, sender=u, body=body, photo=photo)
        notify(other, "message", b.title, t)
        return {}
    p = one(Purchase, number(d, "purchase"), thread=t)
    if a == "review":
        require(buyer and p.state == "completed")
        stars = number(d, "stars", 5)
        require(stars > 0)
        Review.objects.create(purchase=p, stars=stars, body=field(d, "body", 1000))
        notify(other, "review", b.title, t)
    elif a in ("cancel", "accept", "refuse"):
        require(
            p.state == "pending" and buyer == (a == "cancel") and b.state == "available",
            "unavailable",
        )
        if a == "accept":
            b.state = "reserved"
            b.save()
            for rival in b.purchase_set.filter(state="pending").exclude(pk=p.pk):
                change(rival, u, "refused")
            watchers(b)
        change(p, u, {"accept": "accepted", "cancel": "cancelled", "refuse": "refused"}[a])
    else:
        require(p.state == "accepted" and b.state == "reserved")
        if a == "confirm":
            role = "buyer" if buyer else "seller"
            require(not getattr(p, role + "_ok"))
            setattr(p, role + "_ok", True)
            p.save()
            History.objects.create(purchase=p, actor=u, event=role + "_ok")
            if p.seller_ok and p.buyer_ok:
                change(p, u, "completed")
                b.state = "sold"
                b.save()
                watchers(b)
            else:
                notify(other, role + "_ok", b.title, t)
        elif a == "propose":
            dt = parse_datetime(field(d, "date", 40))
            require(dt and timezone.is_aware(dt) and dt > timezone.now())
            p.meeting_set.filter(state="pending").update(state="replaced")
            Meeting.objects.create(purchase=p, proposer=u, date=dt, place=field(d, "place", 180))
            notify(other, "meeting", b.title, t)
        else:
            m = one(Meeting, number(d, "meeting"), purchase=p, state="pending")
            require(m.proposer != u)
            m.state = "accepted" if a == "agree" else "refused"
            m.save()
            notify(other, "meeting_" + m.state, b.title, t)
    return {}


def unread(u):
    return Message.objects.filter(
        Q(thread__buyer=u) | Q(thread__listing__owner=u), seen=False
    ).exclude(sender=u)


def threads(u, d):
    q = Thread.objects.filter(Q(buyer=u) | Q(listing__owner=u))
    s = field(d, "q", 70, True)
    if s:
        q = q.filter(
            Q(listing__title__icontains=s)
            | Q(message__body__icontains=s)
            | Q(buyer__first_name__icontains=s)
            | Q(listing__owner__first_name__icontains=s)
        ).distinct()
    return {
        "threads": [
            {
                "id": t.pk,
                "title": t.listing.title,
                "other": contact(t.buyer if t.buyer != u else t.listing.owner),
                "unread": unread(u).filter(thread=t).count(),
            }
            for t in q.order_by("-id")[:80]
        ]
    }


def conversation(u, d):
    t = party(u, number(d))
    p = t.purchase_set.last()
    buyer = u == t.buyer
    q = t.message_set.order_by("-pk")
    if d.get("before"):
        q = q.filter(pk__lt=number(d, "before"))
    return {
        "title": t.listing.title,
        "listing": t.listing_id,
        "buyer": buyer,
        "other": contact(t.listing.owner if buyer else t.buyer),
        "messages": list(
            reversed(list(q.values("id", "body", "photo", "sender_id", "seen", "created")[:60]))
        ),
        "purchase": t.purchase_set.values().last(),
        "reviewed": bool(p and hasattr(p, "review")),
        "history": list(
            History.objects.filter(purchase__thread=t)
            .values("event", "created", "purchase_id")
            .order_by("id")
        ),
        "meetings": list(Meeting.objects.filter(purchase__thread=t).values().order_by("id")),
    }
