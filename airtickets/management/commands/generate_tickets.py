
import random

from django.core.management.base import BaseCommand

from django.contrib.auth.models import User
from airtickets.models import (
    Profile,
    Flight,
    Seat,
    Ticket
)


class Command(BaseCommand):
    help = "Генерация билетов"

    def handle(self, *args, **options):
        users = list(
            User.objects.filter(profile__role=Profile.Role.client)
        )

        flights = list(Flight.objects.all())
        seats = list(Seat.objects.all())

        if not users or not flights or not seats:
            self.stdout.write(
                self.style.ERROR(
                    "Сначала создайте клиентов, рейсы и места."
                )
            )
            return

        seats_by_plane = {}

        for seat in seats:
            seats_by_plane.setdefault(
                seat.plane_id, []
            ).append(seat)

        available_flights = []

        for flight in flights:
            plane_seats = seats_by_plane.get(
                flight.plane_id, []
            )

            if plane_seats:
                available_flights.append(
                    (flight, plane_seats)
                )

        if not available_flights:
            self.stdout.write(
                self.style.ERROR(
                    "Нет рейсов с подходящими местами."
                )
            )
            return

        count = max(0, 1000 - Ticket.objects.count())
        tickets = []

        for _ in range(count):
            flight, plane_seats = random.choice(
                available_flights
            )

            tickets.append(Ticket(
                client=random.choice(users),
                flight=flight,
                seat=random.choice(plane_seats)
            ))

        Ticket.objects.bulk_create(tickets, batch_size=500)

        self.stdout.write(
            self.style.SUCCESS(
                f"Создано билетов: {count}"
            )
        )
