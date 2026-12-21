from django.core.management.base import BaseCommand
from airtickets.models import Plane, Seat


class Command(BaseCommand):
    help = "Генерация мест"

    def handle(self, *args, **options):
        planes = Plane.objects.all()

        if not planes:
            self.stdout.write(
                self.style.ERROR("Сначала создайте самолёты.")
            )
            return

        letters = ["A", "B", "C", "D", "E", "F"]
        seats = []

        for plane in planes:
            for row in range(1, 101):
                for letter in letters:
                    seats.append(Seat(
                        plane=plane,
                        row_number=row,
                        seat_letter=letter
                    ))

        Seat.objects.bulk_create(seats, batch_size=500)

        self.stdout.write(
            self.style.SUCCESS(
                f"Создано мест: {len(seats)}"
            )
        )