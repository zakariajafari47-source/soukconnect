import os
import re
import sqlite3
import uuid
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError

from .common import require


def folder():
    base = settings.ROOT / "backups"
    base.mkdir(exist_ok=True, mode=0o700)
    return base


def history():
    return sorted([p.name for p in folder().glob("*.sqlite3")], reverse=True)


def checked(name):
    require(re.fullmatch(r"[0-9T-]+[a-f0-9]{8}\.sqlite3", name) and name in history())
    return folder() / name


def copy_db(source, destination):
    with closing(sqlite3.connect(source)) as src, closing(sqlite3.connect(destination)) as dst:
        src.backup(dst)
        if (
            dst.execute("PRAGMA integrity_check").fetchone() != ("ok",)
            or dst.execute("PRAGMA foreign_key_check").fetchone()
        ):
            raise ValidationError("invalid")


def snapshot(daily=False):
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S")
    db = Path(settings.DATABASES["default"]["NAME"])
    if not db.is_file() or (daily and any(n.startswith(stamp[:8]) for n in history())):
        return None
    target = folder() / (stamp + "-" + uuid.uuid4().hex[:8] + ".sqlite3")
    tmp = target.with_suffix(".partial")
    copy_db(db, tmp)
    os.replace(tmp, target)
    for name in history()[settings.RETENTION :]:
        (folder() / name).unlink(missing_ok=True)
    return target.name
