
import random

from django.core.management.base import BaseCommand
from airtickets.models import Aeroport
from faker import Faker


class Command(BaseCommand):
    help = "Генерация аэропортов"

    def handle(self, *args, **options):
        fake = Faker(["ru_RU"])

        count = max(0, 1000 - Aeroport.objects.count())
        aeroports = []

        for _ in range(count):
            aeroports.append(Aeroport(
                name=f"{fake.company()} аэропорт",
                city=fake.city(),
                country=fake.country(),
                iata_code=fake.lexify(text="???").upper()
            ))

        Aeroport.objects.bulk_create(aeroports, batch_size=500)

        self.stdout.write(
            self.style.SUCCESS(
                f"Создано аэропортов: {count}"
            )
        )
