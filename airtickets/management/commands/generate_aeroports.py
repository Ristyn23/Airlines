
from django.core.management.base import BaseCommand
from airtickets.models import Aeroport
from faker import Faker


class Command(BaseCommand):
    def handle(self, *args, **options):
        fake = Faker(['ru_RU'])
        aeroports = []

        for _ in range(1000):
            aeroports.append(Aeroport(
                name=f'{fake.company()} аэропорт',
                city=fake.city(),
                country=fake.country(),
                iata_code=fake.lexify(text='???').upper()
            ))

        Aeroport.objects.bulk_create(aeroports, batch_size=500)
