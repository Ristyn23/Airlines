
import random
from datetime import datetime, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils import timezone
from airtickets.models import Aeroport, Plane, Flight
from faker import Faker


class Command(BaseCommand):
    def handle(self, *args, **options):
        fake = Faker(['ru_RU'])

        aeroports = list(Aeroport.objects.all())
        planes = list(Plane.objects.all())
        flights = []
        today = timezone.localdate()

        for _ in range(1000):
            departure = random.choice(aeroports)
            arrival = random.choice(aeroports)

            while arrival.id == departure.id:
                arrival = random.choice(aeroports)

            departure_date = today + timedelta(
                days=random.randint(1, 365)
            )
            departure_time = fake.time_object()

            departure_datetime = datetime.combine(
                departure_date,
                departure_time
            )

            arrival_datetime = departure_datetime + timedelta(
                hours=random.randint(1, 16),
                minutes=random.choice([0, 15, 30, 45])
            )

            flights.append(Flight(
                number=f"{random.choice(['SU', 'S7', 'DP', 'U6', 'FV'])}{random.randint(100, 9999)}",
                depature_date=departure_date,
                depature_time=departure_time,
                arrival_date=arrival_datetime.date(),
                arrival_time=arrival_datetime.time(),
                depature_aeroport=departure,
                arrival_aeroport=arrival,
                plane=random.choice(planes),
                price=Decimal(random.randint(2500, 120000))
            ))

        Flight.objects.bulk_create(flights, batch_size=500)
