from django.contrib.auth.models import User
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from books.models import (
    Category,
    Config,
    Favorite,
    History,
    Listing,
    Notice,
    Profile,
    Purchase,
    Review,
    Thread,
)

GENRES = [
    ("Romans", "Fiction", "روايات"),
    ("Jeunesse", "Children", "أطفال"),
    ("Essais", "Essays", "دراسات"),
    ("Sciences", "Science", "علوم"),
    ("BD & Manga", "Comics", "قصص مصورة"),
    ("Études", "Education", "تعليم"),
]
DATA = [
    (
        "La Boîte à merveilles",
        "Ahmed Sefrioui",
        0,
        45,
        1,
        "Un enfant raconte son quotidien dans la médina de Fès. Édition de poche, pages intactes.",
    ),
    (
        "L’Alchimiste",
        "Paulo Coelho",
        0,
        55,
        2,
        "Le voyage de Santiago, de l’Andalousie aux pyramides. Quelques marques au crayon.",
    ),
    (
        "Le Petit Prince",
        "Antoine de Saint-Exupéry",
        1,
        35,
        1,
        "Une rencontre dans le désert. Exemplaire illustré, idéal pour une première lecture.",
    ),
    (
        "Atomic Habits",
        "James Clear",
        2,
        90,
        0,
        "Practical ideas for changing everyday habits. English paperback.",
    ),
    (
        "موسم الهجرة إلى الشمال",
        "الطيب صالح",
        0,
        40,
        2,
        "رواية عربية عن العودة إلى قرية على ضفاف النيل. النسخة كاملة.",
    ),
    (
        "Dune",
        "Frank Herbert",
        0,
        75,
        1,
        "Premier volume du cycle d’Arrakis. Dos légèrement marqué.",
    ),
    (
        "Une brève histoire du temps",
        "Stephen Hawking",
        3,
        65,
        2,
        "Du Big Bang aux trous noirs. Édition française.",
    ),
    (
        "Les Misérables",
        "Victor Hugo",
        0,
        60,
        3,
        "Tome I, édition de poche. Couverture usée mais toutes les pages sont présentes.",
    ),
    ("Les Carnets de Cerise", "Joris Chamblain", 4, 65, 1, "Premier tome cartonné, en couleurs."),
    (
        "English Grammar in Use",
        "Raymond Murphy",
        5,
        100,
        2,
        "Intermediate exercises and answer key. Light pencil notes.",
    ),
    ("الأيام", "طه حسين", 2, 30, 2, "سيرة ذاتية في طبعة صغيرة مناسبة للدراسة."),
    (
        "Le Monde de Sophie",
        "Jostein Gaarder",
        1,
        50,
        1,
        "Une introduction à la philosophie à travers les lettres reçues par Sophie.",
    ),
    (
        "Terre des hommes",
        "Antoine de Saint-Exupéry",
        2,
        38,
        1,
        "Récits de vols et de rencontres sur les itinéraires de l’Aéropostale.",
    ),
    ("La Nuit sacrée", "Tahar Ben Jelloun", 0, 42, 2, "Roman marocain, format poche."),
    (
        "Cosmos",
        "Carl Sagan",
        3,
        85,
        2,
        "Illustrated journey through space. Complete English edition.",
    ),
    ("Candide", "Voltaire", 5, 20, 2, "Conte philosophique avec notes pour le lycée."),
]
PEOPLE = [
    ("Salma El Fassi", "Casablanca"),
    ("Yassine Amrani", "Rabat"),
    ("Lina Bennani", "Marrakech"),
    ("Adam Idrissi", "Tanger"),
    ("Meryem Alaoui", "Fès"),
]


class Command(BaseCommand):
    help = "Seed an empty demo or reset only an isolated demo database."

    def add_arguments(self, parser):
        parser.add_argument("--reset-demo", action="store_true")

    @transaction.atomic
    def handle(self, reset_demo, **options):
        if reset_demo:
            if User.objects.exclude(profile__demo=True).exists():
                raise CommandError("Use a separate empty BOOKS_HOME. Existing accounts protected.")
            User.objects.filter(profile__demo=True).delete()
        if User.objects.exists() or Listing.objects.exists():
            raise CommandError("Seed only an empty database")
        Config.objects.get_or_create(pk=1)
        cats = [
            Category.objects.get_or_create(fr=fr, defaults={"en": en, "ar": ar, "rank": i})[0]
            for i, (fr, en, ar) in enumerate(GENRES)
        ]
        people = []
        for i, (name, city) in enumerate(PEOPLE):
            email = f"demo{i}@example.invalid"
            person = User.objects.create_user(email, email=email, first_name=name)
            Profile.objects.create(owner=person, city=city, demo=True, verified=True)
            people.append(person)
        for i in reversed(range(len(DATA))):
            title, author, k, cost, condition, desc = DATA[i]
            book = Listing.objects.create(
                owner=people[i % 5],
                category=cats[k],
                price=cost,
                condition=condition,
                title=title,
                author=author,
                description=desc,
                cover=i + 1,
            )
            for j in range(max(0, 4 - ((i * 3 + 1) % 11))):
                Favorite.objects.create(owner=people[(i + j + 1) % 5], listing=book)
        for i, person in enumerate(people):
            buyer = people[(i + 1) % 5]
            book = Listing.objects.create(
                owner=person,
                category=cats[0],
                price=30,
                condition=1,
                title="Antigone",
                author="Jean Anouilh",
                description="Exemplaire de démonstration.",
                state="sold",
            )
            t = Thread.objects.create(listing=book, buyer=buyer)
            p = Purchase.objects.create(
                listing=book, thread=t, price=30, state="completed", buyer_ok=True, seller_ok=True
            )
            for event, actor in [
                ("pending", buyer),
                ("accepted", person),
                ("buyer_ok", buyer),
                ("seller_ok", person),
                ("completed", person),
            ]:
                History.objects.create(purchase=p, event=event, actor=actor)
            Review.objects.create(
                purchase=p,
                stars=4 + i % 2,
                body="Échange ponctuel, livre conforme à la description.",
            )
            Notice.objects.create(owner=person, thread=t, event="completed", detail=book.title)
        self.stdout.write("Demo ready")
