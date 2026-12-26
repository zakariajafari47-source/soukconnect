import uvicorn
from django.contrib.auth.models import User
from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Initialize and serve Books on loopback. Pass --demo for fictional data on first use."

    def add_arguments(self, parser):
        parser.add_argument("--demo", action="store_true")

    def handle(self, demo, **kwargs):
        call_command("migrate", interactive=False, verbosity=0)
        if demo and not User.objects.exists():
            call_command("seedbooks")
        elif not demo:
            from books.management.commands.seedbooks import GENRES
            from books.models import Category

            if not Category.objects.exists():
                for rank, (fr, en, ar) in enumerate(GENRES):
                    Category.objects.create(fr=fr, en=en, ar=ar, rank=rank)
        uvicorn.run("books.asgi:application", host="127.0.0.1", port=8100)
