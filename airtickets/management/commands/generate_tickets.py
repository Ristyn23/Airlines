
import random

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from airtickets.models import Profile, Flight, Seat, Ticket


class Command(BaseCommand):
    def handle(self, *args, **options):
        users = list(
            User.objects.filter(profile__role=Profile.Role.client)
        )
        flights = list(Flight.objects.all())
        seats = list(Seat.objects.all())

        seats_by_plane = {}

        for seat in seats:
            seats_by_plane.setdefault(
                seat.plane_id, []
            ).append(seat)

        ticket_options = []

        for flight in flights:
            for seat in seats_by_plane.get(flight.plane_id, []):
                ticket_options.append((flight, seat))

        selected_options = random.sample(ticket_options, 1000)
        tickets = []

        for flight, seat in selected_options:
            tickets.append(Ticket(
                client=random.choice(users),
                flight=flight,
                seat=seat
            ))

        Ticket.objects.bulk_create(tickets, batch_size=500)
