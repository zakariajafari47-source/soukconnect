import hashlib
import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core import signing
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.utils.timezone import now

from .common import audit, clean_phone, field, notify, profile, require, upload
from .models import Attempt, Profile

SUBJECTS = {
    "fr": (
        "Confirmer mon adresse",
        "Réinitialiser mon mot de passe",
        "Lien personnel valable une heure.",
    ),
    "en": ("Verify my address", "Reset my password", "Private link valid for one hour."),
    "ar": ("تأكيد بريدي الإلكتروني", "تغيير كلمة المرور", "رابط خاص صالح لمدة ساعة."),
}


def limit(request, action):
    key = hashlib.sha256((request.META["REMOTE_ADDR"] + action).encode()).hexdigest()
    cutoff = now() - timedelta(minutes=10)
    Attempt.objects.filter(created__lt=cutoff).delete()
    require(
        Attempt.objects.filter(key=key).count()
        < (12 if action in ("login", "register", "recover", "resend", "reset") else 100),
        "limited",
    )
    Attempt.objects.create(key=key)


def password(d, u):
    p = d.get("password", "")
    require(8 <= len(p) <= 128, "passwordLength")
    require(not p.isspace(), "passwordBlank")
    try:
        validate_password(p, u)
    except ValidationError as exc:
        codes = {error.code for error in exc.error_list}
        reasons = {
            "password_entirely_numeric": "passwordNumeric",
            "password_too_common": "passwordCommon",
            "password_too_similar": "passwordSimilar",
        }
        reason = next((value for key, value in reasons.items() if key in codes), "weak")
        raise ValidationError(reason) from exc
    u.set_password(p)


def deliver(u, kind, lang):
    token = signing.dumps([u.pk, profile(u).epoch], salt="books." + kind)
    link = settings.ORIGIN + "/#" + kind + "/" + token
    words = SUBJECTS.get(lang, SUBJECTS["fr"])
    title = words[int(kind == "reset")]
    body = f"{title}\n{words[2]}\n{link}"
    if settings.EMAIL_HOST:
        send_mail(title, body, None, [u.email])
    else:
        folder = settings.ROOT / "mail"
        folder.mkdir(exist_ok=True, mode=0o700)
        (folder / (secrets.token_hex(10) + ".txt")).write_text(
            u.email + "\n" + body, encoding="utf8"
        )


def account(r, a, d):
    u = r.user
    lang = d.get("lang")
    if a in ("register", "login", "recover", "resend"):
        email = field(d, "email").lower()
        try:
            validate_email(email)
        except ValidationError as exc:
            raise ValidationError("emailInvalid") from exc
        if a == "register":
            require(not User.objects.filter(username=email).exists(), "duplicate")
            u = User(username=email, email=email, first_name=field(d, "name"))
            password(d, u)
            u.save()
            Profile.objects.create(
                owner=u,
                city=field(d, "city", 80),
                phone=clean_phone(d),
                verified=not settings.VERIFY,
                photo=upload(r.FILES["photo"]) if "photo" in r.FILES else "",
            )
            if settings.VERIFY:
                deliver(u, "verify", lang)
            audit(u, a, u.pk)
            return {"verify": settings.VERIFY}
        if a == "login":
            who = authenticate(r, username=email, password=field_password(d))
            require(who, "badLogin")
            require(profile(who).verified, "unverified")
            login(r, who)
            audit(who, a, who.pk)
            return {}
        found = User.objects.filter(username=email, is_active=True, profile__demo=False).first()
        if found and (a == "recover" or not found.profile.verified):
            deliver(found, "reset" if a == "recover" else "verify", lang)
        return {}
    if a in ("verify", "reset"):
        try:
            uid, epoch = signing.loads(field(d, "token", 400), salt="books." + a, max_age=3600)
        except signing.BadSignature as exc:
            raise ValidationError("expired") from exc
        p = Profile.objects.filter(owner_id=uid, owner__is_active=True, epoch=epoch).first()
        require(p, "expired")
        if a == "reset":
            password(d, p.owner)
            p.owner.save()
        else:
            p.verified = True
        p.epoch += 1
        p.save()
        audit(p.owner, a, uid)
        return {}
    require(u.is_authenticated, "denied")
    if a == "logout":
        logout(r)
        return {}
    p = profile(u)
    if a == "profile":
        u.first_name = field(d, "name")
        p.city = field(d, "city", 80)
        p.phone = clean_phone(d)
        p.muted = d.getlist("mute")
        if d.get("clear"):
            p.photo = ""
        if "photo" in r.FILES:
            p.photo = upload(r.FILES["photo"])
    else:
        require(u.check_password(d.get("current", "")), "badLogin")
        if a == "deactivate":
            require(not u.is_superuser, "denied")
            u.is_active = False
        else:
            password(d, u)
            update_session_auth_hash(r, u)
        p.epoch += 1
        notify(u, "account", a)
    p.save()
    u.save()
    audit(u, a, u.pk)
    if not u.is_active:
        logout(r)
    return {}


def field_password(d):
    value = d.get("password", "")
    require(0 < len(value) <= 128, "badLogin")
    return value
