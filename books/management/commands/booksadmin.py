from getpass import getpass

from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_email
from django.db import transaction

from books.common import audit
from books.models import Profile


class Command(BaseCommand):
    help = "Create a new, verified Books administrator interactively."

    def add_arguments(self, parser):
        parser.add_argument("email")

    def handle(self, email, **kwargs):
        account = email.strip().lower()
        validate_email(account)
        if len(account) > 150 or User.objects.filter(username=account).exists():
            raise CommandError("Use a new email address.")
        pw = getpass("Administrator password: ")
        validate_password(pw, User(username=account, email=account))
        if len(pw) > 128 or pw != getpass("Confirm password: "):
            raise CommandError("Invalid confirmation or length")
        with transaction.atomic():
            u = User.objects.create_superuser(account, account, pw, first_name="Admin")
            Profile.objects.create(owner=u, verified=True, city="Maroc")
            audit(u, "booksadmin", u.pk)
        self.stdout.write("Administrator ready")
