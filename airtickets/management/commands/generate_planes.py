
import random

from django.core.management.base import BaseCommand
from airtickets.models import Plane


class Command(BaseCommand):
    help = "Генерация самолётов"

    def handle(self, *args, **options):
        models = [
            "Airbus A320",
            "Airbus A321",
            "Airbus A330",
            "Boeing 737",
            "Boeing 747",
            "Boeing 777",
            "Boeing 787",
            "Sukhoi Superjet 100"
        ]

        count = max(0, 1000 - Plane.objects.count())
        planes = []

        for _ in range(count):
            planes.append(Plane(
                model=random.choice(models),
                board_number=f"RA-{random.randint(10000, 99999)}"
            ))

        Plane.objects.bulk_create(planes, batch_size=500)

        self.stdout.write(
            self.style.SUCCESS(
                f"Создано самолётов: {count}"
            )
        )
