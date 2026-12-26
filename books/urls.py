from pathlib import Path

from django.conf import settings
from django.core.exceptions import RequestDataTooBig, ValidationError
from django.db import IntegrityError, transaction
from django.http import FileResponse, Http404, JsonResponse
from django.middleware.csrf import get_token
from django.urls import path
from django.views.decorators.http import require_GET, require_POST

from . import accounts, backups, control, market, trade
from .common import audit, config, contact, number, party, profile, require
from .models import Category, Favorite, Image, Message, Notice, Profile


def headers(get_response):
    def run(r):
        res = get_response(r)
        res["Content-Security-Policy"] = (
            "default-src 'self'; img-src 'self' blob: data:;"
            " object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
        )
        res["Cache-Control"] = "private, no-store"
        return res

    return run


@require_GET
def home(r):
    return FileResponse(
        (Path(__file__).parent / "index.html").open("rb"), content_type="text/html; charset=utf-8"
    )


def info(r, a):
    u = r.user
    if u.is_authenticated:
        profile(u)
    result = {
        "csrf": get_token(r),
        "me": {
            **contact(u),
            "admin": u.is_superuser,
            "phone": u.profile.phone,
            "muted": u.profile.muted,
            "email": u.email,
        }
        if u.is_authenticated
        else None,
        "unread": trade.unread(u).count() if u.is_authenticated else 0,
        "alerts": Notice.objects.filter(owner=u, seen=False).count() if u.is_authenticated else 0,
    }
    if a == "init":
        result.update(
            categories=list(Category.objects.values()),
            announcement=config().announcement,
            likes=list(Favorite.objects.filter(owner=u).values_list("listing_id", flat=True))
            if u.is_authenticated
            else [],
        )
    return result


def dispatch(r, a, d):
    u = r.user
    if r.method == "GET":
        if a in ("init", "counts"):
            return info(r, a)
        if a == "catalog":
            return market.catalog(u, d)
        if a == "detail":
            return market.detail(u, number(d))
        if a == "seller":
            return market.seller(number(d))
        require(u.is_authenticated, "denied")
        if a == "threads":
            return trade.threads(u, d)
        if a == "conversation":
            return trade.conversation(u, d)
        if a == "notices":
            return {"notices": list(Notice.objects.filter(owner=u).order_by("-id").values()[:150])}
        if a == "board":
            return control.board(u, d)
        raise Http404
    if a in [
        "register",
        "login",
        "logout",
        "reset",
        "verify",
        "recover",
        "resend",
        "profile",
        "password",
        "deactivate",
    ]:
        return accounts.account(r, a, d)
    require(u.is_authenticated, "denied")
    if a == "seen":
        t = party(u, number(d))
        trade.unread(u).filter(thread=t, pk__lte=number(d, "last")).update(seen=True)
        return {}
    if a in ["save", "pause", "publish", "delete", "favorite"]:
        return market.edit(r, a, d)
    if a in [
        "contact",
        "request",
        "read",
        "send",
        "review",
        "cancel",
        "accept",
        "refuse",
        "confirm",
        "propose",
        "agree",
        "decline",
    ]:
        return trade.trade(r, a, d)
    if a == "report":
        return control.report(u, d)
    if a in [
        "backup",
        "settings",
        "category",
        "drop",
        "suspend",
        "activate",
        "hide",
        "restore",
        "remove",
        "hideReview",
        "restoreReview",
        "resolve",
    ]:
        return control.manage(u, a, d)
    raise Http404


def api(r, a):
    try:
        if r.method == "GET":
            return JsonResponse(dispatch(r, a, r.GET))
        require(r.method == "POST")
        with transaction.atomic():
            accounts.limit(r, a)
        with transaction.atomic():
            return JsonResponse(dispatch(r, a, r.POST))
    except ValidationError as exc:
        code = exc.messages[0]
        return JsonResponse(
            {"error": code if code.isascii() and code.isalpha() else "invalid"},
            status=403 if code == "denied" else 400,
        )
    except (IntegrityError, ValueError, RequestDataTooBig):
        return JsonResponse({"error": "conflict"}, status=409)
    except Http404:
        return JsonResponse({"error": "missing"}, status=404)
    except OSError:
        return JsonResponse({"error": "service"}, status=503)


@require_GET
def photo(r, name):
    if not Profile.objects.filter(photo=name, owner__is_active=True).exists():
        img = Image.objects.filter(path=name).first()
        if img:
            b = img.listing
            if b.owner != r.user and (
                b.hidden or not b.owner.is_active or b.state in ("deleted", "paused")
            ):
                raise Http404
        else:
            m = Message.objects.filter(photo=name).first()
            if not m or r.user not in (m.thread.buyer, m.thread.listing.owner):
                raise Http404
    f = settings.ROOT / "photos" / name
    if not f.is_file():
        raise Http404
    return FileResponse(f.open("rb"), content_type="image/jpeg")


@require_POST
def download(r, name):
    if not r.user.is_superuser:
        raise Http404
    try:
        target = backups.checked(name)
    except ValidationError as exc:
        raise Http404 from exc
    audit(r.user, "download", name)
    return FileResponse(target.open("rb"), as_attachment=True)


urlpatterns = [
    path("", home),
    path("api/<str:a>", api),
    path("photos/<str:name>", photo),
    path("backup/<str:name>", download),
]
