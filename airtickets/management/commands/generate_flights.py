
import random
from datetime import timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils import timezone

from airtickets.models import Aeroport, Plane, Flight
from faker import Faker


class Command(BaseCommand):
    help = "Генерация рейсов"

    def handle(self, *args, **options):
        fake = Faker()

        aeroports = list(Aeroport.objects.all())
        planes = list(Plane.objects.all())

        if len(aeroports) < 2 or not planes:
            self.stdout.write(
                self.style.ERROR(
                    "Сначала создайте аэропорты и самолёты."
                )
            )
            return

        count = max(0, 1000 - Flight.objects.count())
        flights = []

        today = timezone.localdate()

        for _ in range(count):
            departure = random.choice(aeroports)
            arrival = random.choice(aeroports)

            while arrival.id == departure.id:
                arrival = random.choice(aeroports)

            departure_date = today + timedelta(
                days=random.randint(1, 365)
            )

            arrival_date = departure_date + timedelta(
                days=random.randint(0, 1)
            )

            flights.append(Flight(
                number=f"{random.choice(['SU', 'S7', 'DP', 'U6', 'FV'])}{random.randint(100, 9999)}",
                depature_date=departure_date,
                depature_time=fake.time_object(),
                arrival_date=arrival_date,
                arrival_time=fake.time_object(),
                depature_aeroport=departure,
                arrival_aeroport=arrival,
                plane=random.choice(planes),
                price=Decimal(random.randint(2500, 120000))
            ))

        Flight.objects.bulk_create(flights, batch_size=500)

        self.stdout.write(
            self.style.SUCCESS(
                f"Создано рейсов: {count}"
            )
        )
