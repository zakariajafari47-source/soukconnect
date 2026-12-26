import io
import re
import secrets

from django.conf import settings
from django.core.exceptions import ValidationError
from django.http import Http404
from django.shortcuts import get_object_or_404
from PIL import Image, ImageOps

from .models import Audit, Config, Notice, Profile, Thread


def require(ok, code="invalid"):
    if not ok:
        raise ValidationError(code)


def field(d, key, n=150, optional=False):
    value = d.get(key, "").strip()
    require((optional or value) and len(value) <= n and "\x00" not in value)
    return value


def number(d, key="id", limit=2147483647):
    v = field(d, key, 10)
    require(v.isdecimal() and 0 <= int(v) <= limit)
    return int(v)


def one(model, pk, **kw):
    if not str(pk).isdecimal() or len(str(pk)) > 10:
        raise Http404
    return get_object_or_404(model, pk=pk, **kw)


def profile(u):
    return Profile.objects.get_or_create(owner=u, defaults={"verified": u.is_superuser})[0]


def config():
    return Config.objects.get_or_create(pk=1)[0]


def audit(u, action, target):
    Audit.objects.create(actor=u, action=action, target=str(target)[:150])


def notify(u, event, detail, thread=None):
    if event not in profile(u).muted:
        Notice.objects.create(owner=u, event=event, detail=detail[:200], thread=thread)


def upload(file):
    require(file and 0 < file.size <= 5 * 1024**2, "imageError")
    try:
        with Image.open(file, formats=["JPEG", "PNG", "WEBP"]) as im:
            require(im.width * im.height <= 12000000, "imageError")
            im.thumbnail((1400, 1400))
            data = io.BytesIO()
            ImageOps.exif_transpose(im).convert("RGB").save(data, "JPEG", quality=85)
    except (OSError, ValueError, Image.DecompressionBombError, SyntaxError) as e:
        raise ValidationError("imageError") from e
    name = secrets.token_hex(24) + ".jpg"
    folder = settings.ROOT / "photos"
    folder.mkdir(exist_ok=True)
    (folder / name).write_bytes(data.getvalue())
    return name


def contact(u):
    return {
        "id": u.pk,
        "name": u.first_name or "Admin",
        "city": u.profile.city,
        "photo": u.profile.photo,
        "demo": u.profile.demo,
    }


def party(u, i):
    t = one(Thread, i)
    require(u.pk in (t.buyer_id, t.listing.owner_id), "denied")
    return t


def clean_phone(d):
    s = field(d, "phone", 30, True)
    require(not s or re.fullmatch(r"[+\d ()-]{6,30}", s), "phoneInvalid")
    return s
