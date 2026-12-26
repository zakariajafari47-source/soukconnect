from getpass import getpass

from django.conf import settings
from django.contrib.auth import authenticate
from django.contrib.sessions.models import Session
from django.core.management.base import BaseCommand, CommandError
from django.db import connections

from books.backups import checked, copy_db, snapshot
from books.common import audit


class Command(BaseCommand):
    help = "Offline restoration. Stop the application first."

    def add_arguments(self, parser):
        parser.add_argument("name")
        parser.add_argument("--admin", required=True)

    def handle(self, name, admin, **kwargs):
        u = authenticate(username=admin, password=getpass())
        if not (
            u
            and u.is_superuser
            and input("Server stopped? Type RESTORE to overwrite: ") == "RESTORE"
        ):
            raise CommandError("Cancelled")
        source = checked(name)
        temp = settings.ROOT / "restore.partial"
        copy_db(source, temp)
        connections.close_all()
        snapshot()
        copy_db(temp, settings.DATABASES["default"]["NAME"])
        temp.unlink()
        Session.objects.all().delete()
        audit(None, "restore", name)
        self.stdout.write("OK")
